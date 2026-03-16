# Northwind ETL Pipeline with Apache Airflow

## Overview

This project implements an ETL pipeline using Apache Airflow to extract customer data from a PostgreSQL source database, transform it, and load it into a target database.

The pipeline demonstrates orchestration, containerization, and data processing practices used in modern data engineering workflows.

## Architecture

<img src="ETL pipeline with Apache Airflow diagram.png" alt="Diagrama da Arquitetura" width="500">

## Technologies

- Python
- Apache Airflow
- Docker
- PostgreSQL
- Pandas
- SQLAlchemy

## Pipeline Steps

1. Extract customer data from the Northwind database.
2. Convert query results to a Pandas DataFrame.
3. Save the raw data locally as JSON.
4. Load processed data into a target PostgreSQL database.

## Running the Project

1. Start the containers

```bash
docker compose up -d
```

2. Open Airflow UI

```bash
http://localhost:6563
```

3. Trigger the DAG:

```bash
lighthouse_0_northwind_customers_pipeline
```

## Learning Outcomes

This project demonstrates:

- building ETL pipelines with Airflow
- orchestrating workflows with DAGs
- containerized data infrastructure
- debugging Airflow pipelines
- integrating Python, SQL, and Docker
