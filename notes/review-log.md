# Review log

Spaced repetition for interview questions. Written by the `study-companion` skill.
**miss** → back tomorrow · **partial** → in 3 days · **strong** → the interval doubles (at least 7 days, at most 60)

| Term | Topic | Status | Last score | Streak | Interval | Next review |
|---|---|---|---|---|---|---|
| timeit.timeit | [complexity](glossary/complexity.md#timeittimeit) | 🆕 new | – | 0 | 1 | 2026-11-11 |
| defaultdict | [collections](glossary/collections.md#defaultdict) | 🔁 learning | partial | 0 | 3 | 2026-11-12 |
| generator expression | [generators](glossary/generators.md#generator-expression) | 🔁 learning | partial | 0 | 3 | 2026-11-13 |
| Counter | [collections](glossary/collections.md#counter) | 🔁 learning | partial | 0 | 3 | 2026-11-13 |
| the seen set pattern | [complexity](glossary/complexity.md#the-seen-set-pattern) | 🔁 learning | partial | 0 | 3 | 2026-11-13 |
| Hashing and hashable types | [complexity](glossary/complexity.md#hashing-and-hashable-types) | 🔁 learning | partial | 0 | 1 | 2026-11-14 |
| .append() vs .extend() | [lists](glossary/lists.md#append-vs-extend) | 🔁 learning | partial | 0 | 3 | 2026-11-16 |
| pure function (create state inside) | [functions](glossary/functions.md#pure-function-create-state-inside) | 🔁 learning | partial | 0 | 3 | 2026-11-16 |
| sorted() vs list.sort() | [lists](glossary/lists.md#sorted-vs-listsort) | 🔁 learning | strong | 1 | 7 | 2026-11-17 |
| list vs set vs dict | [complexity](glossary/complexity.md#list-vs-set-vs-dict) | 🔁 learning | strong | 1 | 7 | 2026-11-17 |
| Big-O notation | [complexity](glossary/complexity.md#big-o-notation) | 🔁 learning | strong | 1 | 7 | 2026-11-17 |
| string cleaning (lower/replace/split) | [strings](glossary/strings.md#string-cleaning-lower-replace-split) | 🔁 learning | partial | 0 | 1 | 2026-11-19 |
| dict.get() and KeyError | [dicts](glossary/dicts.md#dictget-and-keyerror) | 🔁 learning | strong | 1 | 7 | 2026-11-25 |
| `requests.get()` | [requests-api](glossary/requests-api.md#requestsget) | 🆕 new | – | 0 | 1 | 2026-12-08 |
| type() | [requests-api](glossary/requests-api.md#type) | 🆕 new | – | 0 | 1 | 2026-12-08 |
| str.translate + string.punctuation | [strings](glossary/strings.md#strtranslate-and-stringpunctuation) | 🔁 learning | partial | 0 | 1 | 2026-12-09 |
| re.findall and \w+ | [regex](glossary/regex.md#refindall-and-w) | 🔁 learning | partial | 0 | 1 | 2026-12-09 |
| Response object | [requests-api](glossary/requests-api.md#response-object) | 🔁 learning | partial | 0 | 3 | 2026-12-10 |
| Indexing a string vs a dict | [requests-api](glossary/requests-api.md#indexing-a-string-vs-a-dict) | 🔁 learning | partial | 0 | 3 | 2026-12-10 |
| `json.load` vs `json.loads` | [files-and-json](glossary/files-and-json.md#jsonload-vs-jsonloads) | 🆕 new | – | 0 | 1 | 2026-12-10 |
| `json.dump` vs `json.dumps` | [files-and-json](glossary/files-and-json.md#jsondump-vs-jsondumps) | 🆕 new | – | 0 | 1 | 2026-12-10 |
| `open()` and `with` | [files-and-json](glossary/files-and-json.md#open-and-with) | 🆕 new | – | 0 | 1 | 2026-12-10 |
| HTTP status codes | [requests-api](glossary/requests-api.md#http-status-codes) | 🔁 learning | strong | 1 | 7 | 2026-12-14 |
| `csv.DictWriter` | [files-and-json](glossary/files-and-json.md#csvdictwriter) | 🆕 new | – | 0 | 1 | 2026-12-15 |
| `extrasaction="ignore"` | [files-and-json](glossary/files-and-json.md#extrasactionignore) | 🆕 new | – | 0 | 1 | 2026-12-15 |
| helper function (extract a step) | [functions](glossary/functions.md#helper-function-extract-a-step) | 🔁 learning | partial | 0 | 3 | 2026-12-16 |
| lambda | [functions](glossary/functions.md#lambda) | 🔁 learning | partial | 0 | 3 | 2026-12-16 |

## History

- 2026-11-09 · generator expression · define · miss · "didn't know"
- 2026-11-09 · sorted() vs list.sort() · compare · miss · "didn't know"
- 2026-11-09 · dict.get() and KeyError · predict-output · partial · "error, but not which one or how to avoid it"
- 2026-11-09 · defaultdict · predict-output · partial · "key is added, but not with [] or returned"
- 2026-11-09 · dict.get() and KeyError + defaultdict · compare · partial · "dd side right; .get leaves dict unchanged missing"
- 2026-11-09 · Counter · predict-output · miss · "counted the whole word, not characters"
- 2026-11-09 · defaultdict · define · partial · "listed types; key idea is 'callable'"
- 2026-11-10 · generator expression · compare · partial · "list in memory right; lazy/one-at-a-time and when it matters missing"
- 2026-11-10 · sorted() vs list.sort() · predict-output · strong · "all three right, incl. None from .sort()"
- 2026-11-10 · Counter · predict-output · partial · "counts right; return types wrong, no dict/KeyError contrast"
- 2026-11-10 · list vs set vs dict · scenario · strong · "set, instant lookup vs one-by-one scan"
- 2026-11-10 · Big-O notation · compare · strong · "A O(n²) nested loops, B O(n) one loop"
- 2026-11-10 · Hashing and hashable types · define · partial · "jumps straight to value; word 'hashing' missing"
- 2026-11-10 · Hashing and hashable types · scenario · miss · "said duplicates, suggested set; it's mutability, use tuple"
- 2026-11-10 · the seen set pattern · scenario · partial · "dict.fromkeys right; O(n) memory trade-off missing"
- 2026-11-13 · .append() vs .extend() · predict-output · partial · "append right; extend('E5') iterates the string → 'E', '5', len 5"
- 2026-11-13 · pure function (create state inside) · scenario · partial · "cause right (shared global state); fix not given: move totals = defaultdict(float) inside"
- 2026-11-13 · Hashing and hashable types · predict-output · partial · "a, b, d right after a hint; c unsure: a tuple holding a list is unhashable"
- 2026-11-18 · string cleaning (lower/replace/split) · predict-output · partial · "missed double space → __; join-key risk not named"
- 2026-11-18 · dict.get() and KeyError · scenario · strong · "KeyError named; .get with default unassigned"
- 2026-12-07 · HTTP status codes · predict-output · strong · "404, product id not found"
- 2026-12-07 · Response object · define · partial · "listed parts right; purpose of each missing"
- 2026-12-07 · Indexing a string vs a dict · spot-the-bug · partial · "string vs dict right; missing: strings take integer positions"
- 2026-12-08 · str.translate + string.punctuation · predict-output · partial · "output right after a hint; matching reason missing"
- 2026-12-08 · re.findall and \w+ · predict-output · partial · "list without punctuation right; USB-C split missing"
- 2026-12-09 · json.load vs json.loads · compare · partial · "string vs file right (short answer); filename bug not mentioned"
- 2026-12-13 · helper function (extract a step) · define · partial · "readable/testable/reusable + clear name right; 'one job' and 'pure, no prints/global state' missing; pasted glossary example instead of writing the title-cleaning helper"
- 2026-12-13 · lambda · predict-output · partial · "result {'id': 3, 'value': 200} right; explanation called it a key-value pair (it is the whole order dict); why max needs key= missing"
