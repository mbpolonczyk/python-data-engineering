# Company project: Data Platform Toolkit (working title)

> **Goal:** become an **AI + data engineer + analytics** person by building something my team actually uses: a cheaper semantic layer, standards, a clean notebooks repo, a cost watchdog, a data-quality agent and, finally, an AI onboarding copilot for new sources.

⏱ 2–4 sessions a week · 25–40 min each · one small step per session, ending in a commit or a written result
🏢 **Code lives in the company repo.** This repo is my learning journal: notes, glossary, generic practice snippets, pitch and ADR drafts. **No company code, names, data or credentials here.**

---

> ⏸ **Parked.** The main track is now [python-first.md](python-first.md). Resume here in Block 5 (starting with the 0.1 inventory).

## ▶ Where am I?

**Next up: [Phase 0 · Step 0.1 · Inventory](#phase-0--pitch--scope-1-week)**

📌 The team repo lives in `C:\Users\m.starzyczny\source\repos\data-platform-toolkit` (outside this learning repo). Push it to a new `data-platform-toolkit` repo in the BusinessIntelligence Azure DevOps project, and import `boards-import.csv` into Boards.

*(Update this line after every session.)*

---

## 🗺 The roadmap

Each phase ships something useful on its own. If I stop after any phase, the team still has a working result.

| Phase | Weeks* | Ships | Business value | AI part |
|---|---|---|---|---|
| **0 · Pitch & scope** | 1 | Manager's OK, agreed scope and hours | Permission + visibility | — |
| **1 · AAS cost & future** | 2–4 | Optimised AAS model + options comparison + recommendation | Likely the biggest single € saving | Decides where our AI agent and Fabric data agents can run |
| **2 · Standards + notebooks repo** | 5–8 | Data Platform Handbook + structured Databricks repo with CI | Order, reuse, fewer bugs, easier onboarding | Standards checker + LLM PR review |
| **3 · Cost watchdog** | 9–12 | Daily cost mart + weekly anomaly digest | Ongoing € savings | LLM explains changes and suggests actions |
| **4 · Profiling & quality agent** | 13–16 | Metadata-driven profiler + DQ rules + alerts | Catch bad data before the business does | LLM explains anomalies, proposes rules |
| **5 · Onboarding copilot** | 17–21 | New source → profile, contract, notebook, ADF pipeline (as a PR) | New integrations in hours, not days | Generation + guardrails + evals |
| **6 · Story** | 22 | ADR, internal demo, CV bullets | Career proof | — |

\*Weeks at 3 sessions a week. Busy weeks just stretch the timeline; nothing is "late".

---

## Phase 0 · Pitch & scope (1 week)

- [ ] **0.1 Inventory.** Roughly count ADF pipelines, Databricks notebooks, Azure Functions, and AAS measures without descriptions. In the Azure portal → Cost analysis, find the top 5 most expensive resources. Keep the real numbers at work; write only the *kind* of findings in my notes.
- [ ] **0.2 AI rules.** Find the company AI usage policy and which Azure OpenAI / AI Foundry resources we already have. Can table samples be sent to them?
- [ ] **0.3 Pitch.** Write a 5-line pitch in English: problem → idea → first deliverable → time needed → benefit. *(I correct it.)*
- [ ] **0.4 Talk to my manager.** Agree on scope, hours per week, and where the repo lives.

🗣 English: the pitch, plus phrases for asking for time and support.

---

## Phase 1 · AAS cost & future (≈8 sessions)

**Measure first**
- [ ] **1.1 Current state.** AAS tier, hours running per day, and in Azure Monitor: peak **memory** and peak **QPU**. When is it busy, and when is it idle?
- [ ] **1.2 Who and what connects.** Number of report viewers and their licences (Pro? included in M365 E5?), Excel users, refresh schedule, and **our AI agent** (it uses XMLA/ADOMD, which not every option supports).
- [ ] **1.3 Model size.** Run **VertiPaq Analyzer** (DAX Studio) and list the 10 most expensive columns and tables.

**Optimise what we have (quick wins, no migration)**
- [ ] **1.4 Shrink the model.** Remove unused columns, cut high cardinality (split datetimes, round decimals, integer keys), turn off auto date/time, and switch off attribute hierarchies on hidden columns.
- [ ] **1.5 Right-size the time.** Scale up only for processing, scale down or **pause** at night and on weekends (ADF Web activity / Automation runbook). Use partitions + incremental processing.

**Compare the alternatives**
- [ ] **1.6 Options matrix.** For each option, check cost, max model size, refresh limits, **XMLA support (agent!)**, migration effort, and AI features:
  - optimised AAS (smaller tier + pause schedule)
  - Power BI **Pro** shared capacity
  - Power BI **Premium Per User**
  - **Fabric F SKU** (pay-as-you-go with pause, or reserved; licence rules below and above F64; Direct Lake; Fabric data agents + Copilot)
  - **DirectQuery** to Azure SQL or a Databricks SQL warehouse (cost moves to compute)
- [ ] **1.7 12-month TCO** in a small Python script or spreadsheet: capacity + licences + migration effort, across 3 scenarios (cheapest / balanced / strategic).
- [ ] **1.8 Proof of concept.** Deploy a copy of the model to a Fabric or PPU trial. Test report speed, refresh, and whether **the AI agent can still connect**.
- [ ] **1.9 Recommendation.** Write an ADR + a one-page business case for my manager. 🎤 Present it.

📚 Learn: VertiPaq and columnar compression, DAX Studio, Azure Monitor metrics, Power BI/Fabric licensing, XMLA endpoints, Direct Lake vs Import vs DirectQuery, TCO thinking.
🗣 English: the business case and presenting trade-offs ("Option B saves X but costs us Y…").

---

## Phase 2 · Standards + notebooks repo (≈10 sessions)

**Handbook** (a "brandbook" for the data platform)
- [ ] **2.1** Handbook skeleton: Databases · Integrations (ADF) · Databricks · Azure Functions · Power BI · Semantic layer. Write **Azure SQL naming**: schemas, tables, columns, keys.
- [ ] **2.2** **ADF standards:** naming for pipelines, datasets, linked services and triggers; parameters; folders; error handling.
- [ ] **2.3** **Databricks notebook template:** header, parameters (widgets), logging, idempotent writes.
- [ ] **2.4** **Power BI standards:** theme JSON (colours, fonts), page layout, titles, a report checklist.
- [ ] **2.5** **Semantic-layer description standard:** a template for measure descriptions, display folders, format strings, and a "definition of done" for a measure. Reuse what you learned about model size in Phase 1. *(This helps your team's agent too: better descriptions → better answers.)*

**Repo**
- [ ] **2.6** Repo structure (`src/<lib>`, `notebooks/`, `tests/`, `templates/`, `pyproject.toml`). Move 1–2 notebooks in and pull out shared functions.
- [ ] **2.7** `pytest` for the shared functions, `ruff` for linting.
- [ ] **2.8** CI in Azure DevOps (or GitHub Actions): lint + tests on every PR.
- [ ] **2.9** Deploy jobs with **Databricks Asset Bundles**.
- [ ] **2.10** 🤖 **Standards checker:** a Python script that checks ADF JSON and notebook names against the handbook, plus an LLM prompt that reviews a PR against it.
- [ ] **2.11** 🎤 3-minute demo to the team.

📚 Learn: Python packaging, pytest, Git branching, CI/CD YAML, DABs, JSON parsing, service principals + Key Vault, first LLM API call.

---

## Phase 3 · Cost watchdog (≈10 sessions)

- [ ] **3.1** **How things are billed:** ADF (activity runs, DIUs), Databricks (DBUs + VMs, job vs all-purpose compute), Azure SQL (DTU/vCore, serverless auto-pause), Functions. Write a one-page "cost map" that includes the Phase 1 result.
- [ ] **3.2** Set up a daily **Cost Management export** to ADLS Gen2 (needs permission).
- [ ] **3.3** **Bronze:** ingest the export with PySpark and an explicit schema.
- [ ] **3.4** **Silver:** clean, cast types, map resources to service/owner via tags. Idempotent `MERGE` into Delta.
- [ ] **3.5** **Gold:** daily cost per service/resource/tag with 7-day averages (window functions).
- [ ] **3.6** **Anomaly detection:** rolling mean/std or %-change thresholds.
- [ ] **3.7** **Quick-wins audit:** cluster auto-termination, job clusters, SQL auto-pause, ADF DIUs, Log Analytics retention.
- [ ] **3.8** 🤖 **Weekly digest:** the LLM explains the top changes and suggests actions (structured JSON output, then text).
- [ ] **3.9** Schedule it as a Databricks job and send it to Teams/email.
- [ ] **3.10** 🎤 Measure the € saved and demo it.

📚 Learn: PySpark, Delta, window functions, scheduling, FinOps, structured LLM output.

---

## Phase 4 · Profiling & quality agent (≈9 sessions)

- [ ] **4.1** **What to profile:** completeness, uniqueness, ranges, distributions, freshness, schema. Pick 3 business-critical tables.
- [ ] **4.2** **Metadata-driven config:** a YAML list of tables + rules (no hard-coding).
- [ ] **4.3** **Generic profiler** in PySpark for Delta tables; JDBC for Azure SQL.
- [ ] **4.4** Store profile history in a Delta table.
- [ ] **4.5** **Drift detection** against history.
- [ ] **4.6** **Rules** with Databricks DQX or Great Expectations: warn vs fail.
- [ ] **4.7** 🤖 The LLM explains anomalies in business language and proposes new rules (a human approves them).
- [ ] **4.8** Alerts + a small Power BI DQ dashboard using your Phase 2 theme.
- [ ] **4.9** 🎤 Demo.

📚 Learn: metadata-driven design, JDBC, basic statistics, DQ frameworks, data contracts, observability.

---

## Phase 5 · Onboarding copilot (≈9 sessions)

- [ ] **5.1** **Design the flow.** Inputs: sample file, API docs, SQL table. Outputs: profile, contract YAML, notebook, ADF pipeline JSON, docs. Write it as an **ADR**.
- [ ] **5.2** Run the Phase 4 profiler on a sample.
- [ ] **5.3** 🤖 The LLM proposes a schema + **data contract YAML** (structured output, validated with pydantic).
- [ ] **5.4** Generate the ingestion notebook from the Phase 2 template (Jinja).
- [ ] **5.5** Generate ADF pipeline JSON following the handbook's naming.
- [ ] **5.6** **Guardrails:** the generated output must pass the standards checker and tests, and arrives as a PR for human review.
- [ ] **5.7** **Evals:** use 5 past integrations as test cases and compare generated output with the real one.
- [ ] **5.8** Package it: CLI or AI Foundry agent. 🎤 Demo.
- [ ] **5.9** ⭐ Bonus: generate semantic-model measure descriptions following the 2.5 standard.

📚 Learn: prompt engineering, code generation with templates, guardrails, evals, agents / tool use.

---

## Phase 6 · Story

- [ ] Final ADR + architecture diagram
- [ ] 10-minute internal presentation
- [ ] 3 CV bullets with numbers (€ saved, hours saved, integrations sped up)

---

## 📡 AI Radar (once a week, ~15 min)

One real development: what it is, who builds it, and what it means for my team. Rotate through:

- **Microsoft:** Fabric (data agents, Copilot, Direct Lake, data quality), AI Foundry agents, Power BI Copilot on semantic models, Purview
- **Databricks:** Genie, Agent Bricks, Lakehouse Monitoring, DQX, Unity Catalog metric views, Power BI integration
- **Others:** Snowflake Cortex Analyst, Google BigQuery agents, dbt semantic layer
- **Patterns:** MCP, NL-to-SQL on semantic layers (= my team's agent), evals, LLM cost control, AI-generated data contracts

Output: 3 bullets in that day's note + 1 idea for my company.

## 🗣 Cloud + English (woven into the phases)

| Old track topic | Comes up in |
|---|---|
| Compute: serverless vs clusters vs capacity | Phase 1 (AAS vs Fabric vs DirectQuery) |
| Identity, least privilege, Key Vault, secrets | 2.8–2.9 (service principals for CI) |
| Lakehouse & medallion, Parquet vs Delta | 3.3–3.5, Direct Lake in 1.6 |
| Cost optimisation | Phases 1 and 3 |
| Orchestration, idempotency, backfills | 3.4, 3.9 |
| Observability, SLAs, data contracts | Phase 4, 5.3 |
| ADR | 1.9, 5.1, Phase 6 |

English output each phase: pitch (0), AAS business case (1), handbook + demo (2), cost proposal email (3), incident/DQ alert wording (4), ADR + presentation (5–6).

---

## 📈 Progress

| Phase | Done | Confidence (1–5) | Still shaky | Demo given |
|---|---|---|---|---|
| 0 | | | | — |
| 1 | | | | [ ] |
| 2 | | | | [ ] |
| 3 | | | | [ ] |
| 4 | | | | [ ] |
| 5 | | | | [ ] |
| 6 | | | | [ ] |
