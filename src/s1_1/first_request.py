import requests

response = requests.get("https://dummyjson.com/products/1")
print(response.status_code)
# print(response.text) #response.text is a string, not a dict

print(
    type(response)
)  # Response object; status_code tells me whether it worked, for example 200 or 404. text is the body as a raw string, which I then parse, for example as JSON. headers hold metadata like the content type, and url is the address that was actually called.
print(len(response.text))
print(
    response.headers
)  # metadata about the answer; content-type is useful as it says what format the body is in
print(
    response.text
)  # response.text is a string, it can only be indexed by position, like text[0]. "title" is a key, and keys only work on a dict. So I first have to parse the string into a dict."
