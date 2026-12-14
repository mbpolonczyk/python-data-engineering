# Your task: in src/s1_2/formats.py:

# Get https://dummyjson.com/products/1.
# Parse response.text with json.loads.
# Print the type before and after parsing.
# Print the title and price.

# Predict first: what would response.text["title"] do, and why? You met this in 1.1.

import requests
import json

response = requests.get("https://dummyjson.com/products/1")
product = json.loads(response.text)

print(type(response.text))  
print(type(product))       
print(product["title"]) 
print(product["price"])  

# Add the code above to your script, using your parsed product.
# Make sure the data/ folder exists.
# Print the title read back from the file.
# Open data/product.json and look at it.

# Predict first: what would json.dump(product, f) do if you forgot indent=2? Check afterwards.

# Then say it out loud: "What's the difference between json.load and json.loads?

with open("data/product.json", "w", encoding="utf-8") as f:
    json.dump(product, f, indent=2)

with open("data/product.json", "r", encoding="utf-8") as f:
    loaded = json.load(f)
print(loaded["title"])

# json.loads parses a JSON string, for example response.text. json.load reads from an open file object. 
# The s stands for string. A common bug is passing a filename to json.load, which fails because it expects the opened file,
# not the path. For writing it's the same pattern: dumps returns a string and dump writes to a file.


