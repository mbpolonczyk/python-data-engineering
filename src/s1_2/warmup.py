import string

name = "USB-C cable, 2m!"
table = str.maketrans("", "", string.punctuation)
print(name.translate(table))

# re.findall(pattern, text) reads the text from left to right and returns every match as a list.
# r"..." is a raw string: Python leaves the \ alone, so the regex receives it
# \w is one letter, digit or underscore
# + means one or more in a row
# It keeps collecting characters until it hits one that doesn't fit (space, :, -). 
# That ends the current item, and the next match starts a new one. So USB-C becomes USB, stop at -, then C.

import re

line = "order A17: 2 x USB-C"
print(re.findall(r"\w+", line)) #['order', 'A17', '2', 'x', 'USB', 'C']
print(re.findall(r"[\w-]+", line))

print(re.findall(r"\d+", "order A17: 2 x USB-C")) #digits only ['17', '2']

# Predict:
print(re.findall(r"\w+", "customer_id=C-204")) # ['17', '2']
print(re.findall(r"[\w-]+","SKU AB-100, SKU CD-250")) # ['SKU', 'AB-100', 'SKU', 'CD-250']
print(re.findall(r"\d+","2 boxes, 15 cables")) # ['2', '15']
print(re.findall(r"[\w.]+", "price 9.99 EUR")) # ['price', '9.99', 'EUR']