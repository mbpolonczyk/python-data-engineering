# Python first: interview-ready Python for data engineering

> **Goal:** write data-engineering Python myself, from a blank file, and explain it in an interview. Example: "Write a function that fetches an API page by page, with retries."

⏱ 2 sessions a week · 25–40 min each · about 8 sessions per block, so one block is roughly 4 weeks
🧭 This is the **main track**. The company project (`company-project.md`) is **parked** until Block 4. Nothing there is late.

---

## ▶ Where am I?

**Next up: Block 1 · Session 1.2 · Formats: txt, CSV, JSON** *(1.1 done 2026-12-07)*

*(Update this line after every session.)*

---

## Why the old way did not work, and what changes

| Problem | Fix |
|---|---|
| Too many concepts at once | **One new concept per session.** Everything else is review. |
| Concepts taught in isolation | Every concept is learned **inside one data-engineering task** (call an endpoint, page through results, retry, save). |
| Not enough explanation | Every line of new syntax is explained. Every concept starts from the **simplest possible example**, then grows. |
| No comparisons | Every session has a **"which one when?" table** (list vs tuple vs set vs dict, `json.load` vs `json.loads`, and so on). |
| Code written with AI help | **I type it myself.** Hints come before solutions. A **blank-page drill** every 4th session. |
| Fear of interviews | Every block ends with a **spoken mock interview** on what I built. |

## Small and regular beats big and rare

- **A session can be tiny.** The minimum is 10-15 minutes: recap plus one small step. It still counts, and it moves "Where am I?" forward.
- **Never miss two sessions in a row.** If I'm tired, I do "5 minutes" (2 flashcards).
- **No extras.** No AI Radar, no side topics, no Cloud lessons until the plan reaches them. If a session is cut short, the rest moves to the next one; nothing is lost.
- **Coming back after a gap:** I pick up from the next step, with no catching up.

## The shape of every session (25–40 min)

1. **Recap (5 min):** 2 questions from the last session or the review log.
2. **Concept (8 min):** the smallest example, then one step more. Syntax explained line by line.
3. **Compare (4 min):** a small table: when to use which, and why.
4. **I build (12–15 min):** a short task, typed by me. Done means it runs and I can explain each line.
5. **Say it out loud (3 min):** the interview question for today, answered in 3–4 sentences.

Short on time? Do only steps 1 and 4, or "5 minutes" (2 flashcards). Both count as a session.

---

## The spine: one function that grows

All blocks build on one thing, `fetch_all(url)`. It starts as 3 lines and ends as a tested, retrying, paginated, validated client.

```
Session 1.1   requests.get(url)
Session 1.6   + try/except + timeout
Session 1.7   + retries with backoff
Session 2.2   + pagination (while loop → generator)
Session 2.6   + dedupe + group by id
Session 3.x   + logging, config, secrets, tests
Session 4.x   + validation, incremental loads
```

I use a free public API (e.g. DummyJSON) so no company data is ever needed.

---

## Block 1 · Call an endpoint (8 sessions)

*I can call an API, read the answer, and handle things going wrong.*

| # | Session | New concept (only one) | Interview angle |
|---|---|---|---|
| 1.1 | **First request** | `pip install requests` vs `uv add`, `import`, `requests.get`, `status_code`, `.text` | "What is in the response object?" |
| 1.2 | **Formats: txt, CSV, JSON** | `open()` + `with`, `json.loads` vs `json.load`, `json.dumps`, `csv` module | "JSON vs CSV vs Parquet: when which?" |
| 1.3 | **JSON is dicts and lists** | `dict` and `list` syntax, indexing, nested access, `.get()` | "What happens on a missing key?" |
| 1.4 | **Loops over records** | `for`, `if`, building a new list, f-strings | "Walk me through your loop." |
| 1.5 | **Writing a function** | `def`, parameters, `return`, default values. How to *design* one: inputs → output → name | "Write `fetch_page(url, page)`." |
| 1.6 | **When it breaks** | `try / except`, `raise_for_status`, `timeout`, which exceptions to catch | "What can go wrong with an API call?" |
| 1.7 | **Retries** | retry loop, backoff (`time.sleep`), what to retry (5xx, 429, timeouts) and what not (4xx) | "Describe your retry policy." |
| 1.8 | **Build + mock interview** | Put 1.5–1.7 together in `fetch_json(url)`; blank-page drill | "Write it live, explain it." |

## Block 2 · Pages and collections (8 sessions)

*I can pull a full dataset and clean it with the right data structure.*

| # | Session | New concept | Interview angle |
|---|---|---|---|
| 2.1 | **Pagination patterns** | page/limit, offset, cursor, "next" link; the `while` loop | "How do you page through an API?" |
| 2.2 | **`fetch_all`** | `while` + stop condition, `list.extend` vs `append` | "How do you know when to stop?" |
| 2.3 | **Generators** | `yield`, lazy vs list | "Why a generator for pages?" |
| 2.4 | **list vs tuple** | syntax, mutability, unpacking | "When a tuple?" |
| 2.5 | **dict vs set** | lookup speed, uniqueness, hashing in plain words | "Dedupe a million IDs." |
| 2.6 | **Group and count** | `Counter`, `defaultdict`, comprehensions | "Count orders per customer." |
| 2.7 | **Sort, zip, enumerate** | `sorted(key=...)`, `zip`, `enumerate` | "Top 5 by value." |
| 2.8 | **Build + mock interview** | `fetch_all` → dedupe → group → write JSONL | "Whiteboard the whole flow." |

## Block 3 · Pipeline hygiene (8 sessions)

*My code looks like production code.*

`pathlib` and files · `logging` · config, environment variables and secrets (and where Azure Key Vault fits) · modules and imports · simple classes · `pytest` with a mocked API · type hints · build + mock interview.

## Block 4 · Real pipelines (8 sessions)

*I can load data reliably.*

Validation with `pydantic` or `dataclasses` · pandas basics · SQL with DuckDB or SQLite · incremental loads (watermark) · idempotent writes · then a first look at PySpark.

## Block 5 · Bridge to work

Use the skills on a real task: call the **Azure Cost Management API** or pause **Analysis Services** with a REST call from Python. This restarts the company project at **Phase 3 (cost watchdog)**, which is mostly API calls and DataFrames, and then Phase 1. Block 5 is the moment to do the 0.1 inventory and the pitch.

---

## 🎤 Interview checklist: "can I write this from a blank file?"

Tick each one only when I did it without help, and could explain it.

- [ ] `fetch_json(url)` with timeout and error handling
- [ ] Retry with exponential backoff, and say which errors to retry
- [ ] Paginate (page/offset/cursor) and stop correctly
- [ ] Generator that yields pages
- [ ] Dedupe a list of records by key (and give the Big-O)
- [ ] Group and count with `defaultdict` / `Counter`
- [ ] Read and write JSON, CSV and JSONL
- [ ] Explain list vs tuple vs set vs dict in 30 seconds
- [ ] Write a pytest test with a mocked API
- [ ] Explain idempotency and incremental loads

---

## 🧱 What stays from the old setup

- **Glossary and review log:** keep them. The old review items are due again, so I will restart them **2 per session, oldest first**, with no catching up.
- **Old 12-week day cards** (`week-*.md`): reference only. I use them as extra reading when a session needs more depth (week 2: files and tests, week 3: REST APIs, week 4: sources, week 5: validation).
- **AI Radar:** paused. It comes back in Block 4 as a 15-minute extra, once a week at most.
- **English:** no separate English sessions. I only get feedback on my "say it out loud" answers.
- **Cloud (Azure):** introduced inside the blocks (Key Vault in Block 3, ADLS in Block 4, Cost Management API in Block 5), not as separate sessions.
