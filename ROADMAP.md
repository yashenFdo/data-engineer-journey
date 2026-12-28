# Data Engineering · FlyOnMap study plan

This is the earlier 16-week plan. For the current course, see [OrderFlow](OrderFlow/README.md).

**28 December 2026 – 21 April 2027** · 3 hours a day, Monday to Saturday. Sundays are free.

## Goal

Use sample booking events to build a daily report by 8 AM. Count confirmations and cancellations. Loading the same file twice must give the same totals. If a file is missing, mark the report as incomplete. Write a README so another person can run the project.

[First lesson](01-fundamentals/01-data-engineering.md) · [Day 1 SQL](01-fundamentals/02-day-01.md) · [Darshil Parmar’s video](https://youtu.be/5ubG_ui8cfM)

## Where to start

Apply what you learned about grain, duplicate records, GROUP BY, WHERE and HAVING to booking history. Write the queries again without help during SQL practice. In week 3, review consistency and isolation in ACID.

### Week 1 · Follow a booking from the app to the report

| Day | Goal | Task |
|---|---|---|
| Mon 28 Dec | Compare current status and event history | Draw the booking and event tables for the example below. |
| Tue 29 Dec | Identify how data is generated, stored, collected, transformed and served | Draw the steps from the app to the report. Mark where data is stored. |
| Wed 30 Dec | Compare OLTP and OLAP | Explain one query that updates a booking and one that summarizes the day. |
| Thu 31 Dec | Define what one row represents | Add two events for one booking. Explain why each event needs its own ID. |
| Fri 1 Jan | Build the report | Count events by status in SQL. Check the totals by hand. |
| Sat 2 Jan | Test with new data | Add a new booking and a duplicate event. Find the cause of any wrong count. |

### First lab · Use paper or Obsidian

All three events happened on the same day. Each row records one change in status.

| Event | Booking | Time | Status |
|---|---|---|---|
| E1 | 101 | 09:00 | CONFIRMED |
| E2 | 102 | 10:00 | CONFIRMED |
| E3 | 101 | 14:00 | CANCELLED |

1. Make a table showing the final status of each booking at the end of the day.
2. How many bookings were confirmed today? How many were still confirmed at the end of the day?
3. How long did it take to cancel booking 101? What information would you lose if you kept only the final status?
4. Create another example and answer the same three questions on your own.

<details>
<summary>Check your answers after you try</summary>

Booking 101 was cancelled. Booking 102 was confirmed. Two bookings were confirmed during the day, and one was still confirmed at the end. Booking 101 was cancelled five hours after confirmation. You need both timestamps to calculate that gap.

</details>

## A three-hour session

| Minutes | Task |
|---|---|
| 0–15 | Repeat yesterday’s task without notes. |
| 15–45 | Learn one idea through an example. |
| 45–75 | Work through an example with help. |
| 75–85 | Take a break. |
| 85–150 | Try the lab on your own with different input. |
| 150–170 | Compare the expected and actual results. Fix a mistake and test again. |
| 170–180 | Save your notes or code to GitHub. Write down where to start next time. |

At the end of each week, show your work, explain one decision and predict what will happen when the input changes. Start the next session with the hardest part.

## Weekly plan

Six sessions a week for 16 weeks gives you 96 sessions. With the last three days, the plan allows up to 297 hours. Earlier sessions are separate.

| Week | Focus | Saturday demo |
|---|---|---|
| 01 | Lifecycle, source systems, OLTP/OLAP | Draw a booking timeline and sketch the report. |
| 02 | PostgreSQL, keys, joins, grouping | Show a report by country and its test cases. |
| 03 | Transactions, ACID, window functions | Roll back a failed cancellation and query the latest status. |
| 04 | Python, CSV, JSON, Parquet | Validate records in Python and separate invalid rows. |
| 05 | Storage, warehouse, lake, lakehouse | Choose storage for one dataset. Explain the cost and the queries it must support. |
| 06 | Batch ingestion, incremental loads, CDC | Load the same file twice and compare counts. |
| 07 | ETL/ELT, star schema, SCD Type 2 | Find the hotel category at the time of a booking, even after the category changes. |
| 08 | dbt, staging, data quality | Make tests fail for a duplicate key and a missing hotel. Fix both problems. |
| 09 | Airflow, retries, backfill | Send an alert for a missing day and rerun only that day. |
| 10 | AWS S3 and Athena | Run a cloud query if you have AWS lab access. Otherwise, query Parquet locally and sketch the cloud setup. |
| 11 | Streaming and Kafka | Compare the needs of a batch report and a live cancellation alert. |
| 12 | Spark basics | Compare a PySpark summary with the PostgreSQL result. |
| 13 | Serving, BI, ML basics | Show the daily report and list the features available at prediction time. |
| 14 | DataOps, contracts, governance | Rename a column to trigger a test failure. Remove sensitive fields from the report. |
| 15 | End-to-end project | Run one command to turn new input into a validated report. |
| 16 | Portfolio and interviews | Run the demo on a fresh setup and explain two design choices in English. |

**19–21 April** · Finish a missed lab, do a mock interview and give the final demo. If time is short, focus on getting the pipeline working and spend less time on Kafka and Spark. The ML section introduces feature preparation and data leakage.

## Video guide

This plan adapts the FoodCo example in the video for FlyOnMap. Watch the relevant section as you work through each week.

- [01:15 · Two books](https://www.youtube.com/watch?v=5ubG_ui8cfM&t=75s) — Use *Fundamentals of Data Engineering* as the main guide. Read *Designing Data-Intensive Applications* to learn how databases work.
- [02:17 · Lifecycle](https://www.youtube.com/watch?v=5ubG_ui8cfM&t=137s) and [03:44 · OLTP / OLAP](https://www.youtube.com/watch?v=5ubG_ui8cfM&t=224s)
- [05:10 · Formats and storage](https://www.youtube.com/watch?v=5ubG_ui8cfM&t=310s)
- [10:09 · Ingestion](https://www.youtube.com/watch?v=5ubG_ui8cfM&t=609s)
- [13:34 · Transformation and modeling](https://www.youtube.com/watch?v=5ubG_ui8cfM&t=814s)
- [18:39 · Serving](https://www.youtube.com/watch?v=5ubG_ui8cfM&t=1119s)
- [20:01 · Orchestration, DataOps and governance](https://www.youtube.com/watch?v=5ubG_ui8cfM&t=1201s)
- [23:35 · End-to-end walkthrough](https://www.youtube.com/watch?v=5ubG_ui8cfM&t=1415s)
