# From local lab to tool demonstration

Use the same fixtures. Pick one stretch task in a flexible slot. Document what ran locally, what was only designed and what you measured. These do not require a paid cloud account.

| Week | Extension | Evidence |
|---|---|---|
| 2 | Package the CSV validator in Docker with a read-only input mount | Clean exit on good input and nonzero on malformed input |
| 5 | Compare CSV, JSON, Avro and Parquet for projecting two columns | Size, median scan time, schema behavior, machine details |
| 7 | Write two local Iceberg snapshots and compare prior reads with a folder of files | Snapshot IDs and row counts. Discuss Delta and Hudi alternatives |
| 8 | PostgreSQL stock test with two terminals, BEGIN and conditional UPDATE in A, same update in B, then COMMIT A | B affects zero rows. Reset stock and repeat with ROLLBACK A |
| 9 | Sketch AWS S3 raw and curated prefixes, Glue catalogue, Athena queries and Redshift alternative | Partition scan estimate and a cost trade-off |
| 10 | Port staging and mart to dbt, add uniqueness and non-null tests | Failed and repaired test log |
| 11 | Implement extract, check and publish as an Airflow DAG | Rerun one logical date without duplicates |
| 12–13 | Capture a local PostgreSQL order change via Debezium into Kafka, key by order ID and restart a consumer | Source change, offset and replay reconciliation |
| 15 | Compare PySpark groupBy on uniform and skewed inputs locally | Plan, partitions and measured timings |
| 16 | Draft Terraform for separate raw and report readers and validate locally without applying | Access matrix, validation and no credentials |
| 17–18 | Give a read-only BI consumer or AI assistant a curated metric view | Challenge one answer against SQL. Check a time-based feature for leakage |
| 19 | Draft CI to run tests and block publication on schema failure | Red and green checks, plus a rollback note |
