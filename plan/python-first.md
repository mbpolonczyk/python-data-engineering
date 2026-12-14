# Python first: ready for my new job by 1 April 2027

> **Goal:** on **1 April 2027** I start as a **data analytics engineer** (Azure, Azure SQL, Power BI / DAX). I want to write data-engineering Python and PySpark myself, from a blank file, and explain it in an interview and on the job.

⏱ 2 sessions a week · 25–40 min each · about 28 sessions between now and 1 April
🧭 This is the **main track**. Power BI / DAX is my strong area, so it only gets a short optional corner (see below). The old company project (`company-project.md`) is **retired** because I am changing jobs. The file stays as reference only.

---

## ▶ Where am I?

**Next up: Block 1 · Session 1.3 · JSON is dicts and lists** *(1.1 done 2026-12-07 · 1.2 done 2026-12-14)*

*(Update this line after every session.)*

---

## The calendar (28 session slots, 1–2 spare)

| Block | What I can do at the end | Sessions | Done by |
|---|---|---|---|
| 1 · Call an endpoint | Call an API, read the answer, handle failures and retries | 5 left (1.3–1.7) | **10 Jan** |
| 2 · Pages and collections | Pull a full dataset, dedupe and group it | 4 | **24 Jan** |
| 3 · Pipeline hygiene | My code looks like production code (files, logging, secrets, tests, types) | 4 | **7 Feb** |
| 4 · pandas and Azure SQL | Clean data, talk to Azure SQL, load incrementally and safely | 4 | **21 Feb** |
| 5 · PySpark | Read, transform, join, write Delta, and explain performance | 8 | **21 Mar** |
| 6 · Capstone + final mock | One end-to-end pipeline, spoken mock interview | 2 | **28 Mar** |
| Buffer | Catch-up, or rest | 1–2 | **31 Mar** |

The calendar assumes 1 session in each of the two Christmas / New Year weeks and 2 in every other week.

**Catch-up rule:** if I fall more than 2 sessions behind, I drop the lowest-priority session of the current block. I do **not** move the 1 April date. Priority order: PySpark (Block 5) > pandas + Azure SQL (Block 4) > Blocks 1–3 polish.

---

## Why the old way did not work, and what changes

| Problem | Fix |
|---|---|
| Too many concepts at once | **One new concept per session.** Everything else is review. |
| Concepts taught in isolation | Every concept is learned **inside one data-engineering task** (call an endpoint, page through results, retry, save, transform). |
| Not enough explanation | Every line of new syntax is explained. Every concept starts from the **simplest possible example**, then grows. |
| No comparisons | Every session has a **"which one when?" table** (list vs tuple vs set vs dict, `json.load` vs `json.loads`, pandas vs PySpark, and so on). |
| Code written with AI help | **I type it myself.** Hints come before solutions. A **blank-page drill** every 4th session. |
| Fear of interviews | Every block ends with a **spoken mock interview** on what I built. |

## Small and regular beats big and rare

- **A session can be tiny.** The minimum is 10-15 minutes: recap plus one small step. It still counts, and it moves "Where am I?" forward.
- **Never miss two sessions in a row.** If I'm tired, I do "5 minutes" (2 flashcards).
- **No extras** except the optional corner below. If a session is cut short, the rest moves to the next one; nothing is lost.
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

Blocks 1–4 build on one thing, `fetch_all(url)`. It starts as 3 lines and ends as a tested, retrying, paginated client that lands data in Azure SQL. Block 5 redoes the same flow in PySpark.

```
Session 1.1   requests.get(url)
Session 1.6   + try/except + timeout
Session 1.7   + retries with backoff
Session 2.1   + pagination (while loop)
Session 2.2   + generator
Session 2.4   + dedupe + group by id
Session 3.x   + logging, config, secrets, tests
Session 4.x   + pandas checks, load to Azure SQL, incremental loads
Session 5.x   same data in PySpark → Delta
```

I use a free public API (e.g. DummyJSON) so no company data is ever needed.

---

## Block 1 · Call an endpoint (done by 10 Jan)

*I can call an API, read the answer, and handle things going wrong.*

| # | Session | New concept (only one) | Interview angle |
|---|---|---|---|
| 1.1 | **First request** ✅ | `pip install requests` vs `uv add`, `import`, `requests.get`, `status_code`, `.text` | "What is in the response object?" |
| 1.2 | **Formats: txt, CSV, JSON** ✅ | `open()` + `with`, `json.loads` vs `json.load`, `json.dumps`, `csv` module | "JSON vs CSV vs Parquet: when which?" |
| 1.3 | **JSON is dicts and lists** | `dict` and `list` syntax, indexing, nested access, `.get()` | "What happens on a missing key?" |
| 1.4 | **Loops over records** | `for`, `if`, building a new list, f-strings | "Walk me through your loop." |
| 1.5 | **Writing a function** | `def`, parameters, `return`, default values. How to *design* one: inputs → output → name | "Write `fetch_page(url, page)`." |
| 1.6 | **When it breaks** | `try / except`, `raise_for_status`, `timeout`, which exceptions to catch | "What can go wrong with an API call?" |
| 1.7 | **Retries + build `fetch_json(url)`** | retry loop, backoff (`time.sleep`), what to retry (5xx, 429, timeouts) and what not (4xx). Blank-page drill + mini mock | "Describe your retry policy. Write it live." |

## Block 2 · Pages and collections (done by 24 Jan)

*I can pull a full dataset and clean it with the right data structure.*

| # | Session | New concept | Interview angle |
|---|---|---|---|
| 2.1 | **Pagination + `fetch_all`** | page/limit, offset, cursor, "next" link; `while` + stop condition, `list.extend` vs `append` | "How do you page through an API, and how do you know when to stop?" |
| 2.2 | **Generators** | `yield`, lazy vs list (this idea comes back in Spark) | "Why a generator for pages?" |
| 2.3 | **dict vs set (and list vs tuple)** | lookup speed, uniqueness, hashing in plain words, unpacking | "Dedupe a million IDs." |
| 2.4 | **Group and count + build + mock** | `Counter`, `defaultdict`, comprehensions, `sorted(key=...)`. Build: `fetch_all` → dedupe → group → write JSONL | "Count orders per customer. Whiteboard the whole flow." |

## Block 3 · Pipeline hygiene (done by 7 Feb)

*My code looks like production code.*

| # | Session | New concept | Interview angle |
|---|---|---|---|
| 3.1 | **Files and paths** | `pathlib`, reading and writing JSONL | "How do you handle files safely?" |
| 3.2 | **Logging, config, secrets** | `logging`, environment variables, **Azure Key Vault** (where secrets live, how Python reads them) | "How do you keep credentials out of code?" |
| 3.3 | **Tests** | `pytest` with a mocked API | "How do you test code that calls an API?" |
| 3.4 | **Modules + type hints + build + mock** | split code into modules, `import`, type hints | "How do you structure a small pipeline repo?" |

## Block 4 · pandas and Azure SQL (done by 21 Feb)

*I can clean data, load it to Azure SQL, and load it again without duplicates.*

| # | Session | New concept | Interview angle |
|---|---|---|---|
| 4.1 | **pandas basics** | `read_json`, select, filter, `groupby`, `merge` (SQL ideas in pandas syntax) | "pandas vs SQL: when which?" |
| 4.2 | **Data quality checks** | nulls, duplicates, dtypes, simple assertions | "How do you check a dataset before loading it?" |
| 4.3 | **Python to Azure SQL** | `pyodbc` or SQLAlchemy, parameterised queries, Entra ID login instead of passwords | "Why parameters and not f-strings in SQL?" |
| 4.4 | **Incremental + idempotent loads + build + mock** | watermark, `MERGE` (upsert), safe reruns | "What is idempotency, and why does it matter?" |

## Block 5 · PySpark (done by 21 Mar)

*I can read, transform, join and write data in Spark, and explain what it is doing. This is the biggest gap, so it gets the most sessions. I practise in a Databricks notebook (Community or my own free workspace), with synthetic data.*

| # | Session | New concept | Interview angle |
|---|---|---|---|
| 5.1 | **Spark mental model** | driver vs executors, **lazy evaluation**, transformation vs action, DataFrame vs pandas | "Why is Spark lazy?" |
| 5.2 | **Read with a schema** | `spark.read`, explicit schema vs `inferSchema`, CSV / JSON / Parquet | "Why define a schema yourself?" |
| 5.3 | **Column transformations** | `select`, `filter`, `withColumn`, `pyspark.sql.functions` | "Clean this messy column in PySpark." |
| 5.4 | **Aggregations and window functions** | `groupBy().agg()`, `Window`, `row_number` (dedupe: latest row per id) | "Latest record per customer: how?" |
| 5.5 | **Joins** | join types, broadcast join, duplicate columns after joins | "How do you join a big table with a small one?" |
| 5.6 | **Writing data** | Parquet vs Delta, write modes, `partitionBy`, **ADLS Gen2** paths | "Overwrite vs append: which is safe to rerun?" |
| 5.7 | **Performance basics** | shuffle, partitions, `cache`, `explain`, small-files problem | "A Spark job is slow. What do you check first?" |
| 5.8 | **Delta Lake + mock** | Delta `MERGE`, time travel, schema evolution. Mock interview on Block 5 | "How do you upsert in Delta?" |

## Block 6 · Capstone + final mock (done by 28 Mar)

| # | Session | What |
|---|---|---|
| 6.1 | **Capstone** | One small end-to-end pipeline on synthetic data: API → PySpark → Delta (ADLS-style paths) → Azure SQL table → a table my Power BI report could use. A README and a diagram. A good CV and GitHub item. |
| 6.2 | **Final mock interview** | Spoken, 30 minutes, on the capstone plus the checklist below. I tick the checklist honestly and list what still feels shaky for the first weeks at work. |

---

## 🎨 Optional corner: Power BI + AI (10 min, end of a block, skippable)

I already feel confident in Power BI and DAX, so this is **not** a lesson. It is one idea per block on how to use AI to make reports standard, fast and professional. If a session ran long, I skip the corner: Python and PySpark come first.

| Corner | After | Idea (business example) |
|---|---|---|
| A | Block 1 | **A report repo.** Power BI projects (PBIP / TMDL) in Git, folder structure, naming conventions, and how AI can review changes. Business example: two analysts change the same report without overwriting each other. |
| B | Block 2 | **Brand book to theme.** Turn a brand book into a theme JSON and a report template so every report looks the same. Business example: a new report in an hour that already looks on-brand. |
| C | Block 3 | **AI-assisted standards.** Instruction files for naming, measure documentation and DAX style, so AI drafts follow my team's rules. Business example: automatic documentation of a semantic model for the next person. |
| D | Block 4 | **Report QA and new Power BI features.** A review checklist for reports, plus a **web search for the latest Power BI updates** at that time, with one business use for each. Also how incremental refresh connects to the watermark idea from 4.4. |
| E | Block 5 | **From Delta to a report.** How the tables I build in Spark and Azure SQL feed a semantic model (import vs DirectQuery vs Direct Lake in Fabric), with a cost and speed comparison. |

I check current Power BI news with web search when we reach corners D and E, not from memory.

---

## 🎤 Interview checklist: "can I write this from a blank file?"

Tick each one only when I did it without help, and could explain it.

**Python**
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

**pandas, Azure SQL, PySpark**
- [ ] Data quality checks in pandas (nulls, duplicates, dtypes)
- [ ] Load to Azure SQL with parameters and an idempotent `MERGE`
- [ ] Read a file in PySpark with an explicit schema
- [ ] Latest row per id with a window function
- [ ] Broadcast join, and say when to use it
- [ ] Write Delta and upsert with `MERGE`
- [ ] Explain lazy evaluation, shuffle and partitions in plain words

---

## 🧱 What stays from the old setup

- **Glossary and review log:** keep them. The old review items are due again, so I will restart them **2 per session, oldest first**, with no catching up.
- **Old 12-week day cards** (`week-*.md`): reference only. I use them as extra reading when a session needs more depth (week 2: files and tests, week 3: REST APIs, week 5: validation, week 6: SQL, weeks 7–10: DataFrames and PySpark).
- **AI Radar:** paused. The Power BI + AI corner above replaces it for now.
- **English:** no separate English sessions. I only get feedback on my "say it out loud" answers.
- **Cloud (Azure):** introduced inside the blocks (Key Vault in 3.2, Azure SQL in Block 4, ADLS Gen2 and Delta in Block 5), not as separate sessions.
