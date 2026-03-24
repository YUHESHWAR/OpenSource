---
description: Workflow to extract comprehensive data for all 2025 movies
---

# Workflow: Building the 2025 Movies Dataset

This workflow outlines the most reliable and efficient approach to fetching movie data (Release Date, Director, Music Director, IMDB Rating, Rotten Tomatoes Rating, Length, Genre, Language) for the year 2025.

We will use a combination of **TMDB (The Movie Database) API** and **OMDb (Open Movie Database) API** to avoid anti-bot measures typical of heavy web scraping. TMDB provides excellent structured metadata (including precise crew roles like Music Directors), while OMDb provides ratings from IMDB and Rotten Tomatoes.

## Prerequisites

1. **Python Environment Setup**:
   Ensure you have a Python environment (like Jupyter Notebook) ready. Install the required libraries:
   ```bash
   pip install requests pandas python-dotenv tqdm
   ```
2. **Get API Keys** (Both are free and quick to obtain):
   - **TMDB API Key**: Register at [The Movie Database (TMDB)](https://www.themoviedb.org/settings/api).
   - **OMDb API Key**: Register at [OMDb API](http://www.omdbapi.com/apikey.aspx).

## Step-by-Step Implementation

### Step 1: Discover 2025 Movies (TMDB API)
Use TMDB's Discover endpoint to get a massive list of all movies released in 2025.
- **Endpoint**: `GET https://api.themoviedb.org/3/discover/movie?primary_release_year=2025`
- **Action**: Loop through the paginated results (e.g., pages 1 to 50, or however many you need).
- **Extract**: `id` (TMDB ID), `title`, `release_date`, `original_language`.

### Step 2: Fetch detailed Movie Metadata & Crew (TMDB API)
For each Movie ID retrieved in Step 1, you need to make specific calls to grab the runtime, genres, and crew details:
- **Endpoint 1 (Details)**: `GET https://api.themoviedb.org/3/movie/{movie_id}`
  - **Extract**: `imdb_id`, `runtime` (Length in minutes), and `genres` (extract the name of each genre).
- **Endpoint 2 (Credits)**: `GET https://api.themoviedb.org/3/movie/{movie_id}/credits`
  - **Action**: Iterate over the `crew` list.
  - **Extract**:
    - **Director**: Find the crew member where `job == "Director"`.
    - **Music Director**: Find the crew member where `job == "Original Music Composer"` or check for the composer role.

### Step 3: Fetch Ratings (OMDb API)
Now that you have the `imdb_id` (e.g., "tt1234567") from Step 2, use it to query OMDb to get reliable ratings. Using the IMDb ID ensures you query the exact correct movie!
- **Endpoint**: `GET http://www.omdbapi.com/?i={imdb_id}&apikey=YOUR_OMDB_KEY`
- **Extract**:
  - `imdbRating` (The IMDB rating out of 10.0).
  - `Ratings` array: Loop through it to find the source `"Rotten Tomatoes"` and extract its `Value` (e.g., "85%").

### Step 4: Data Processing in Pandas
- Store all the extracted fields for each movie into a Python dictionary, and append them to a list.
- Convert the list into a Pandas DataFrame in your `movies.ipynb` notebook:
  ```python
  import pandas as pd
  df = pd.DataFrame(movie_data_list)
  ```
- **Clean the data**:
  - Handle potential missing values (e.g., if a movie doesn't have a Rotten Tomatoes score yet).
  - Flatten lists (like joining genres with a comma: `"Action, Sci-Fi"`).

### Step 5: Save to CSV
- Export your final, combined dataset to a CSV file to publish to Kaggle:
  ```python
  df.to_csv("movies_2025_dataset.csv", index=False)
  ```

## Alternative Strategies (Web Scraping)
If you prefer not to rely solely on APIs, you can scrape data from Wikipedia.
- **How**: You can use `BeautifulSoup` to parse Wikipedia pages such as "List of 2025 box office number-one films" or detailed regional film list pages (e.g., "List of American films of 2025").
- **Limitation**: Finding IMDB and Rotten Tomatoes ratings via web scraping directly from their sites is highly discouraged and fragile, as they employ strict Cloudflare protections and frequently change their HTML structures. The API strategy listed above is the safest and most professional industry standard for building such datasets.
