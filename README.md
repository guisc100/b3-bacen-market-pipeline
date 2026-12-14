# B3 + Bacen Market Data Pipeline

An end-to-end data pipeline that ingests public Brazilian market data (B3 historical
quotes and Banco Central do Brasil SGS time series), orchestrates it with Apache Airflow,
models it into a star schema with dbt, and serves it through a warehouse.

> Status: work in progress (week 1 of 8).

## Architecture
(diagram to be added in week 8)

## Data sources
- B3 historical quotes (COTAHIST), https://www.b3.com.br
- Banco Central do Brasil, SGS time series, https://dadosabertos.bcb.gov.br

Raw data is downloaded by the pipeline and is not stored in this repository.

## Run locally
    docker compose up -d
    # Airflow UI: http://localhost:8080
    # Postgres: localhost:5432 (db: market, user: dw)

## Roadmap
- [ ] Week 1: environment and raw B3 ingestion
- [ ] Week 2: COTAHIST parser with tests
- [ ] Week 3: Bacen SGS ingestion
- [ ] Week 4: bronze load with idempotent upsert
- [ ] Week 5: dbt staging and dimensions
- [ ] Week 6: gold star schema, incremental models
- [ ] Week 7: orchestration, data quality, dashboard
- [ ] Week 8: cloud migration plan and final docs
