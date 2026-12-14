# Fetch https://dummyjson.com/products?limit=5 with requests.
# Take the list under the "products" key from the JSON.
# Write only id, title and price to products.csv with DictWriter.
# Open the file and check it has 1 header row plus 5 data rows.

import requests
import json
import csv

response = requests.get("https://dummyjson.com/products?limit=5")
response.raise_for_status()  # stops here with a clear error if the request failed
data = json.loads(response.text)  # the whole response (a dict)
# print(data.keys())
products = data["products"]  # the list of product dicts

with open("data/products.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(
        f, fieldnames=["id", "title", "price"], extrasaction="ignore"
    )  # it skips extra keys and writes only requested three columns
    writer.writeheader()
    writer.writerows(products["products"])

# APIs return JSON, so I keep the raw response as JSON: it preserves nesting and types, and I can transform it later without losing anything. 
# I'd use CSV when a business user needs to open the data in Excel, for example a sample so they can pick the columns they need. 
# For large analytical data I'd go for Parquet, which is typed and compressed."