import os
import requests
from dotenv import load_dotenv

load_dotenv()
APP_ID = os.getenv("APP_ID")
API_KEY = os.getenv("API_KEY")
INDEX_NAME = os.getenv("INDEX_NAME")

HEADERS = {
    "x-algolia-application-id": APP_ID,
    "x-algolia-api-key": API_KEY,
    "Content-Type": "application/json"
}

print(f"Testing with APP_ID={APP_ID}")

# 1. Test Browse endpoint (often bypasses 1000 limit)
URL_BROWSE = f"https://{APP_ID}-dsn.algolia.net/1/indexes/{INDEX_NAME}/browse"
r1 = requests.post(URL_BROWSE, headers=HEADERS, json={})
print("Browse Status:", r1.status_code)
if r1.status_code == 200:
    print("Cursor in browse?", 'cursor' in r1.json())

# 2. Test Facet endpoint (fallback if browse is blocked)
URL_QUERY = f"https://{APP_ID}-dsn.algolia.net/1/indexes/{INDEX_NAME}/query"
r2 = requests.post(URL_QUERY, headers=HEADERS, json={"params": "hitsPerPage=0&facets=batch"})
print("Facet Status:", r2.status_code)
if r2.status_code == 200:
    data = r2.json()
    batches = list(data.get('facets', {}).get('batch', {}).keys())
    print(f"Found {len(batches)} batches via facet.")
