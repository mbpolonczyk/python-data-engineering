# Requests and APIs

Calling endpoints from Python: the `requests` library, responses, status codes and the first types you meet doing it.

### `requests.get()`
**What:** Sends a GET request to a URL (like opening it in a browser) and returns a Response object. It is not text yet. Needs `pip install requests` and `import requests`.
```python
import requests
response = requests.get("https://dummyjson.com/products/1")
print(response.status_code)  # 200
```
**Gotcha:** `get()` doesn't raise an error on a 404 or 500. It returns normally, so you must check the status code yourself.
**Interview line:** "I call the endpoint with `requests.get`, then check the status before using the body."
**Related:** [Response object](#response-object), [HTTP status codes](#http-status-codes)
_Learned: Session 1.1 · 2026-12-07_

### Response object
**What:** The "parcel" `requests.get()` returns. It holds several things: `.status_code` (a number), `.text` (the body as one string), `.headers` (metadata such as `content-type`) and `.url` (the address actually called).
```python
print(type(response))   # <class 'requests.models.Response'>
print(len(response.text))  # 1510 characters
```
**Gotcha:** `.text` is a plain string, not a dict. `response.text["title"]` raises a `TypeError`.
**Interview line:** "I get a Response object: status code, headers, the raw body, and the URL. I parse the body, for example as JSON."
**Related:** [`requests.get()`](#requestsget), [Indexing a string vs a dict](#indexing-a-string-vs-a-dict)
_Learned: Session 1.1 · 2026-12-07_

### HTTP status codes
**What:** A number in every response that says how the call went: 200 OK, 404 not found (wrong address or id), 429 too many requests (slow down), 5xx the server broke.
```python
requests.get("https://dummyjson.com/products/99999").status_code  # 404
```
**Gotcha:** 4xx means the problem is on your side (don't retry blindly). 5xx and 429 are usually worth retrying later.
**Interview line:** "4xx is the caller's mistake, 5xx is the server's. I retry 5xx and 429, not other 4xx."
**Related:** [`requests.get()`](#requestsget)
_Learned: Session 1.1 · 2026-12-07_

### Indexing a string vs a dict
**What:** Square brackets mean different things by type. A string (or list) is indexed by position (an integer), a dict by key.
```python
"hello"[0]            # 'h'
{"title": "Mascara"}["title"]  # 'Mascara'
"hello"["title"]      # TypeError: string indices must be integers, not 'str'
```
**Gotcha:** Data from an API arrives as a string. You must parse it into a dict (next session: `json`) before using keys.
**Interview line:** "A string can only be indexed by position. To use keys, I parse the JSON into a dict first."
**Related:** [Response object](#response-object)
_Learned: Session 1.1 · 2026-12-07_

### `type()`
**What:** Asks Python what kind of thing a value is, which tells you what you can do with it.
```python
type(5)        # <class 'int'>
type("hi")     # <class 'str'>
type([1, 2])   # <class 'list'>
```
**Gotcha:** When you get a `TypeError`, print `type(x)` first. The value is often a different type than you thought.
**Interview line:** "When something behaves oddly I check its type first."
**Related:** [Response object](#response-object)
_Learned: Session 1.1 · 2026-12-07_
