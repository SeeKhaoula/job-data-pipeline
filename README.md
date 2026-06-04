# Job Data Pipeline Project

## Project Overview

This project is a simple end-to-end data engineering pipeline built with Python and Pandas.

The pipeline reads raw job market data from CSV files, processes it through multiple data layers (Bronze, Silver, and Gold), tracks processed files, generates analytical datasets, logs pipeline activity, and validates transformations using automated tests.

The main objective of this project is to practice core data engineering concepts such as data transformation, pipeline design, testing, logging, and project organization.

---

## Technologies Used

- Python
- Pandas
- Pytest
- Schedule
- Git

---

## Project Architecture

```text
Raw CSV Data
      ↓
Fetch Layer
      ↓
Bronze Layer
      ↓
Silver Layer
      ↓
Gold Layer
      ↓
Analytics Outputs
```

---

## Folder Structure

```text
job_pipeline_project/

│
├── raw_csv/
│
├── clean_csv/
│
├── silver_csv/
│
├── gold_csv/
│
├── metadata/
│   └── processed_files.txt
│
├── logs/
│
├── config/
│   └── paths.py
│
├── fetch_data/
│   └── mockaroo_fetcher.py
│
├── transform/
│   ├── bronze_transform.py
│   ├── silver_transform.py
│   └── gold_transform.py
│
├── utils/
│   └── registry_utils.py
│
├── tests/
│   ├── test_fetcher.py
│   ├── test_transform.py
│   ├── test_silver.py
│   └── test_gold.py
│
├── logger.py
├── main.py
├── scheduler.py
├── requirements.txt
└── README.md
```

---

## Pipeline Workflow

### Step 1 – Fetch Raw Data

The pipeline loads raw job data from a CSV file located in the `raw_csv` directory.

---

### Step 2 – Bronze Layer

The Bronze layer performs basic cleaning operations:

- Remove records with missing salary values
- Normalize job titles
- Convert date columns to datetime format

The cleaned dataset is saved into the `clean_csv` directory.

---

### Step 3 – Silver Layer

The Silver layer prepares data for analysis by applying additional business transformations:

- Remove duplicate records
- Create salary categories (Low, Medium, High)
- Extract posting year
- Extract posting month
- Create a readable remote work status field

The processed dataset is saved into the `silver_csv` directory.

---

### Step 4 – Gold Layer

The Gold layer generates analytical datasets:

#### Jobs by Month

Shows the number of job postings for each month.

#### Remote vs On-Site Jobs

Compares remote jobs with on-site jobs.

#### Average Salary by Job Title

Calculates the average salary for each job title.

The generated datasets are stored inside the `gold_csv` directory.

---

### Step 5 – Registry System

The project includes a simple registry mechanism that tracks already processed files.

This prevents the pipeline from processing the same file multiple times unnecessarily.

Processed files are stored in:

```text
metadata/processed_files.txt
```

---

### Step 6 – Logging

Pipeline execution events are recorded in:

```text
logs/pipeline.log
```

This makes it easier to monitor pipeline execution and troubleshoot issues.

---

### Step 7 – Automated Testing

Pytest is used to validate different parts of the pipeline.

Current tests cover:

- Data loading
- Bronze transformations
- Silver transformations
- Gold transformations

Run all tests with:

```bash
python -m pytest
```

---

## How to Run the Project

### Install Dependencies

```bash
pip install pandas
pip install pytest
pip install schedule
```

### Run the Pipeline

```bash
python main.py
```

### Run the Scheduler

```bash
python scheduler.py
```

### Run Tests

```bash
python -m pytest
```

---

## Features

- Multi-layer data architecture (Bronze, Silver, Gold)
- Modular project structure
- Configuration-based path management
- Registry system for processed files
- Logging system
- Automated testing
- Analytical dataset generation
- Easy-to-extend architecture

---

## Future Improvements

Potential future enhancements include:

- PostgreSQL integration
- Docker containerization
- Apache Kafka integration
- Apache Airflow orchestration
- Streamlit dashboard
- Cloud deployment
- Data quality monitoring
- Real-time data ingestion

---

## Learning Goals

This project was created to practice and understand:

- Data pipeline architecture
- ETL concepts
- Data transformation techniques
- Project organization
- Logging and monitoring
- Automated testing
- Software engineering best practices in data projects