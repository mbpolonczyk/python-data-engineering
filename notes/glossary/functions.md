# Functions

How to write functions that behave predictably in a pipeline.

### Pure function (create state inside)
**What:** A function whose result depends **only on its inputs** and that changes nothing outside itself. So anything it builds up (a dict, list or counter) is created *inside* the function, and each call starts fresh.
```python
from collections import defaultdict
totals = defaultdict(float)              # ❌ created once, shared by every call
def bad_totals(orders):
    for o in orders:
        totals[o["customer"]] += o["value"]
    return dict(totals)

def good_totals(orders):
    totals = defaultdict(float)          # ✅ fresh on every call
    for o in orders:
        totals[o["customer"]] += o["value"]
    return dict(totals)

orders = [{"customer": "Anna", "value": 120}]
bad_totals(orders); bad_totals(orders)   # {'Anna': 240.0}, doubled on the 2nd call
good_totals(orders); good_totals(orders) # {'Anna': 120.0}, same every time
```
**Gotcha:** The sneakier version is a mutable default argument: `def f(orders, totals={})`. The `{}` is created only once, so it's shared between calls too (Day 12).
**SQL/Spark twin:** This is the same idea as an **idempotent** job: re-running yesterday's load must not double the revenue.
**Interview line:** "I keep transformations pure: state is created inside the function and the result depends only on the input. That makes them easy to test and safe to re-run."
**Related:** [defaultdict](collections.md#defaultdict)
_Learned: Day 9 · 2026-11-09_

### Helper function (extract a step)
**What:** Move one self-contained step, like a long chain of operations, into a small named function, so the main code says *what* happens and the helper hides *how*.
```python
import re
def to_words(text):
    """Turn a sentence into a list of clean, lowercase words."""
    return re.findall(r"[\w']+", text.lower())

to_words("Great drill, great price!")   # ['great', 'drill', 'great', 'price']

def clean_title(title):
    """Return a product title in lowercase, trimmed, with '-' replaced by a space."""
    return title.lower().strip().replace("-", " ")

clean_title("  Cordless-Drill  ")        # 'cordless drill'
```
**Two properties to remember:** (1) **One job**, and the name says what it returns (`clean_title`, not `process`). (2) **Pure:** no prints and no global state, so the same input always gives the same output.
**Gotcha:** Because it is pure, you can unit-test it alone with edge cases (`""`, `"Bad!!"`, double spaces).
**Interview line:** "When a line gets long I pull it into a helper, so it's readable, reusable and testable on its own."
**Related:** [Pure function](#pure-function-create-state-inside), [`re.findall`](regex.md#refindall-and-w)
_Learned: Day 9 · 2026-11-09 · Seen again: Session 1.2_

### `lambda`
**What:** A tiny function with no name, written on one line: `lambda inputs: result`. Used when you need to hand a small piece of code to another function.
```python
orders = [{"id": 1, "value": 120}, {"id": 2, "value": 80}]
sorted(orders, key=lambda o: o["value"])     # sort by value: id 2 first
max(orders, key=lambda o: o["value"])        # {'id': 1, 'value': 120}
```
**Gotcha:** One expression only, no statements or `return`. If it needs a name or more than one line, write a normal `def`.
**Also:** `max(orders, key=lambda o: o["value"])` returns the **whole order dict**, not just the value. `key=` tells `max` what to compare; without it, Python can't compare dicts and raises `TypeError`.
**SQL/Spark twin:** Spark UDFs are often written as lambdas: `udf(lambda s: s.lower())`.
**Interview line:** "I use a lambda for one-off keys, like `sorted(..., key=lambda o: o['value'])`; anything reusable gets a real `def`."
**Related:** [`timeit.timeit`](complexity.md#timeittimeit), [`sorted()` vs `list.sort()`](lists.md#sorted-vs-listsort)
_Learned: Day 10 · 2026-11-10 · Seen again: Session 1.2_
