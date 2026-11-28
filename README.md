# aws-batch-data-platform

> **Status: Work in progress / under construction.** This is a personal portfolio project. Expect incomplete pieces, breaking changes, and rough edges.

A reproducible batch ELT pipeline that downloads data from a public API or dataset, writes partitioned Parquet to Amazon S3, registers the tables in the AWS Glue Data Catalog, and transforms and queries them with Amazon Athena and dbt. Airflow runs locally in Docker Compose, and Python dependencies are managed with `uv`.

The project focuses on one end-to-end pipeline with data quality checks, idempotent runs, cost controls, tests, and clear documentation. See [docs/PROJECT_PLAN.md](docs/PROJECT_PLAN.md) for the architecture and implementation plan.
