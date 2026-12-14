# Files and JSON

Reading and writing files, and turning JSON text into Python data and back.

### `open()` and `with`
**What:** `open(path, mode, encoding="utf-8")` opens a file. Mode `"r"` reads, `"w"` writes. `with ... as f:` closes the file for you, even if an error happens inside.
```python
with open("data/note.txt", "w", encoding="utf-8") as f:
    f.write("order A17 shipped")
with open("data/note.txt", "r", encoding="utf-8") as f:
    print(f.read())   # order A17 shipped
```
**Gotcha:** `"w"` **erases** an existing file the moment you open it. Use `"a"` to add to the end.
**Interview line:** "I open files with `with`, so they are always closed, and I set the encoding to UTF-8 explicitly."
**Related:** [`json.load()` vs `json.loads()`](#jsonload-vs-jsonloads)
_Learned: Session 1.2 · 2026-12-09_

### `json.load()` vs `json.loads()`
**What:** Both turn JSON text into Python data (a dict or a list). `loads` takes a **string** (the `s`), `load` takes an **open file**.
```python
import json
json.loads('{"id": 1, "price": 9.99}')      # {'id': 1, 'price': 9.99}
with open("data/product.json", encoding="utf-8") as f:
    product = json.load(f)                  # reads and parses the file
```
**Gotcha:** `json.load("data/product.json")` fails with `AttributeError: 'str' object has no attribute 'read'`. It wants the opened file, not the filename.
**Interview line:** "`loads` parses a string, like `response.text`. `load` reads an open file. The `s` stands for string."
**Related:** [`json.dump()` vs `json.dumps()`](#jsondump-vs-jsondumps), [Indexing a string vs a dict](requests-api.md#indexing-a-string-vs-a-dict)
_Learned: Session 1.2 · 2026-12-09_

### `json.dump()` vs `json.dumps()`
**What:** The other direction, from Python data to JSON. `dumps` **returns a string**. `dump` **writes into an open file**. `indent=2` makes the output easy to read.
```python
json.dumps({"id": 1, "price": 9.99})        # '{"id": 1, "price": 9.99}'
with open("data/product.json", "w", encoding="utf-8") as f:
    json.dump({"id": 1}, f, indent=2)
```
**Gotcha:** Without `indent`, everything ends up on one line. That is fine for machines and hard for people.
**Interview line:** "`dumps` gives me a string, `dump` writes to a file. I use `indent` when a person will read the file."
**Related:** [`json.load()` vs `json.loads()`](#jsonload-vs-jsonloads)
_Learned: Session 1.2 · 2026-12-09_

### `csv.DictWriter`
**What:** Writes a list of dicts into a CSV file. The dict keys become the column names, and each dict becomes one row.
```python
import csv
products = [{"id": 1, "title": "Drill", "price": 120}, {"id": 2, "title": "Saw", "price": 80}]
with open("data/products.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["id", "title", "price"])
    writer.writeheader()          # first row: id,title,price
    writer.writerows(products)    # one row per dict
```
**Gotcha:** Pass `newline=""` to `open`, or Windows adds a blank line between rows. And give `writerows` the **list** of records (`data["products"]`), not the whole API response (`data`).
**Interview line:** "JSON keeps nesting and types, so I store raw API data as JSON. I write CSV when a business user needs to open it in Excel."
**Related:** [`open()` and `with`](#open-and-with), [`json.load()` vs `json.loads()`](#jsonload-vs-jsonloads)
_Learned: Session 1.2 · 2026-12-14_

### `extrasaction="ignore"`
**What:** An option for `csv.DictWriter`. By default, a dict with a key that is not in `fieldnames` raises `ValueError`. With `extrasaction="ignore"`, the extra keys are skipped, so you write only the columns you chose.
```python
with open("data/one.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["id", "title"], extrasaction="ignore")
    writer.writeheader()
    writer.writerow({"id": 1, "title": "Drill", "rating": 4.5})   # row: 1,Drill
```
**Gotcha:** It switches off the safety check, so a misspelled key is skipped without a warning. Open the output file and look at it.
**SQL/Spark twin:** `SELECT id, title FROM products` · `df.select("id", "title")`
**Interview line:** "API records have many fields. I choose the columns I need explicitly and ignore the rest."
**Related:** [`csv.DictWriter`](#csvdictwriter)
_Learned: Session 1.2 · 2026-12-14_
