# OrderFlow · Data Engineering / 2027

**Extract the ZIP file and double-click `index.html`.** Start with the session shown on the dashboard. On GitHub, open [Week 1](weeks/01.md).

[Backup & chat handoff](BACKUP.md) · [Data dictionary](DATA.md) · [References](SOURCES.md)

**One capstone · Four demos · 120 sessions · 280 scheduled hours**  
4 January – 29 May 2027 · Sundays are free. Mar 29–Apr 4 is the catch-up break. Dates are suggestions. If you miss a day, resume the first unfinished card.

## Study dashboard

Open [index.html](index.html) locally. Moving from START.html? Export your existing progress first, then use Backup → Import progress. Activity tracks dated completions, with Sundays optional. Quick mode records partial work. Use the full session to mark it complete. Curriculum includes search, reading and all 20 labs. Projects contains the acceptance criteria.

If serving the repository root, open the OrderFlow/ subdirectory. Keep logs, personal notes, textbooks and credentials out of published folders. The private dashboard displays your first name and initials. The standalone Pages export uses a neutral greeting. Run Python locally.

## First 15 minutes

1. Open this folder in VS Code. In the terminal run these separately using Python 3.10+ (Ubuntu uses python3 instead of py).

       py lab.py 1
       py lab.py test

2. Why would counting all 11,200 rows as orders give the wrong result? Look at order 130. In sql/01.sql try SELECT * FROM raw WHERE order_id=130 ORDER BY arrival. Run py lab.py 1 again. Keep your experiment in evidence/ and restore the original query.
3. SQL files each contain one query. Every run generates a fresh SQLite database and prints up to 30 rows. events.csv is a sample export. Editing it only affects exercises that read CSV directly. py lab.py export overwrites that export.
4. Save your evidence. Export progress.json and keep it with your code. The weekly SQL and outputs are worked starters. Your assignment is to build the extended components yourself.

## Pace

Mon–Fri 120 min · 10 recall + 20 theory + 60 lab + 20 tests + 10 notes. Sat 240 min · 20 plan + 90 build + 15 break + 45 recovery + 30 demo + 10 save + 30 flexible. One new concept maximum. First try unaided. Challenge AI output with a counterexample. No AI required.

The previous 216 hours of assignments remain across all 20 weeks. Weeks 1–16 add 3 hours each for independent practice and recovery. Weeks 17–20 add 4 each for integration and interviews. 216 + 48 + 16 = 280. When overwhelmed, take the 15-minute option and leave the day open.

## Tool depth

Python standard library and SQLite are enough to start. PostgreSQL, dbt, Airflow, CDC connectors, Kafka, Spark, Iceberg, Terraform and AWS integration are extension work. Local simulations do not establish experience operating those services. [Extension criteria](EXTENSIONS.md). [Manual checklist](PROGRESS.md).

## Assessment
Score every four weeks out of 100. Correctness 35, recovery 25, reproducibility 15, design reasoning 15, independent spoken explanation 10. Target 80 with all acceptance checks passing. Any duplicate revenue, oversell or unrecoverable output requires a retest. Keep a separate README and demo for each component in evidence/. The capstone connects the same components.


## Jan • Order quality pipeline

A payment retries and a cancellation arrives early. Produce clean orders and an exception log.

**Acceptance** — 11,200 raw rows → 11,000 unique events → 10,000 orders → 9,000 active. Show 100 missing amounts and 769 delayed events. Total must survive replay.

- 2027-01-04 • [01 Event quality](weeks/01.md) • DDIA 2017 ch 1 • video L1,16
- 2027-01-11 • [02 Python validation](weeks/02.md) • DDIA 2017 ch 4 • video L3,16
- 2027-01-18 • [03 SQL and grain](weeks/03.md) • DDIA 2017 ch 2 • video L2
- 2027-01-25 • [04 Distributions](weeks/04.md) • DDIA 2017 ch 1 • video L2

## Feb • Inventory and sales warehouse

Model order facts, historical customer attributes and stock. Include a schema diagram and reproducible index benchmark.

**Acceptance** — No double-counted joins. Two buyers compete for one unit and exactly one reservation succeeds. Show before/after plans and measured timings.

- 2027-02-01 • [05 Storage and indexes](weeks/05.md) • DDIA 2017 ch 3 • video L3,4
- 2027-02-08 • [06 Warehouse modelling](weeks/06.md) • DDIA 2017 ch 2 • video L11
- 2027-02-15 • [07 Lakehouse design](weeks/07.md) • DDIA 2017 ch 3,10 • video L5,6,13
- 2027-02-22 • [08 Transactions](weeks/08.md) • DDIA 2017 ch 7 • video L2

## Mar • Recoverable batch pipeline

Build daily revenue marts with a validation gate, backfill command and audit log.

**Acceptance** — Break the schema, stop publication, restore it and retry. Rebuilding one day must match a clean full run for that day.

- 2027-03-01 • [09 Batch pipelines](weeks/09.md) • DDIA 2017 ch 10 • video L7,10
- 2027-03-08 • [10 Transformations](weeks/10.md) • DDIA 2017 ch 4,12 • video L13
- 2027-03-15 • [11 Orchestration](weeks/11.md) • DDIA 2017 ch 10 • video L15
- 2027-03-22 • [12 CDC and ordering](weeks/12.md) • DDIA 2017 ch 11 • video L8

## Apr • Order event stream

Replay changes by arrival day through a local queue. Resolve late events and recover after a crash.

**Acceptance** — Order 130 stays cancelled. Replay after a lost checkpoint must match the batch totals. Report lag and partition skew. Label Kafka simulations honestly.

- 2027-04-05 • [13 Streaming](weeks/13.md) • DDIA 2017 ch 11 • video L7,9
- 2027-04-12 • [14 Replication and failure](weeks/14.md) • DDIA 2017 ch 5,8,9 • video L9
- 2027-04-19 • [15 Partitioning and Spark](weeks/15.md) • DDIA 2017 ch 6,10 • video L12
- 2027-04-26 • [16 Cloud and governance](weeks/16.md) • DDIA 2017 ch 8,12 • video L17

## May • Integrated capstone

Connect ingestion, warehouse, batch and event views. Add simulated delivery data, a BI report, demand baseline and a runbook.

**Acceptance** — Rebuild from scratch. Reconcile daily totals, explain one discrepancy and demonstrate recovery live. Show MAE, test output, a measured benchmark and a five-minute demo.

- 2027-05-03 • [17 BI and delivery](weeks/17.md) • DDIA 2017 ch 12 • video L14
- 2027-05-10 • [18 ML readiness](weeks/18.md) • DDIA 2017 ch 10,11 • video L14
- 2027-05-17 • [19 DataOps and AI review](weeks/19.md) • DDIA 2017 ch 1,12 • video L16,17
- 2027-05-24 • [20 Portfolio defence](weeks/20.md) • DDIA 2017 ch 1,12 • video L18

See DATA.md for definitions, SOURCES.md for reading and PROGRESS.md for session handover.
