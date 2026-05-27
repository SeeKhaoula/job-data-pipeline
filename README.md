# Job Data Pipeline Project

## 1. Project Overview

This project is a simple data engineering pipeline built with Python.

The pipeline reads raw job data from a CSV file, applies bronze-level transformations, saves cleaned data, logs pipeline activity, and runs automated tests.

The main goal of this project is to practice:

* Project architecture
* Modular programming
* Data transformation
* Logging systems
* Scheduling pipelines
* Automated testing

---

## 2. Technologies Used

* Python
* Pandas
* Pytest
* Schedule

---

## 3. Project Architecture

Raw CSV Data → Fetch Layer → Bronze Transformation → Clean CSV Output

---

## 4. Folder Structure

```text
job_pipeline_project/

│
├── clean_csv/
├── config/
│   └── paths.py
│
├── fetch_data/
│   └── mockaroo_fetcher.py
│
├── logs/
│
├── raw_csv/
│
├── tests/
│   ├── test_fetcher.py
│   └── test_transform.py
│
├── transform/
│   └── bronze_transform.py
│
├── .gitignore
├── logger.py
├── main.py
├── scheduler.py
└── requirements.txt
```

---

## 5. Pipeline Workflow

### Step 1 — Fetch Raw Data

The pipeline reads raw CSV data from the `raw_csv` folder.

### Step 2 — Bronze Transformation

The transformation layer:

* Removes rows with missing salary values
* Cleans job titles
* Converts dates into datetime format

### Step 3 — Save Clean Data

The cleaned dataset is saved into the `clean_csv` folder.

### Step 4 — Logging

Pipeline execution logs are saved inside:

```text
logs/pipeline.log
```

### Step 5 — Automated Tests

Pytest is used to verify:

* Data loading
* Data transformation
* Null value handling

---

## 6. How To Run The Project

### Install dependencies

```bash
pip install pandas
pip install pytest
pip install schedule
```

### Run the pipeline

```bash
python main.py
```

### Run scheduler

```bash
python scheduler.py
```

### Run tests

```bash
python -m pytest
```

---

## 7. Features

* Modular project structure
* Config-based paths
* Bronze data transformation
* Logging system
* Scheduler automation
* Automated testing

---

## 8. Future Improvements

Possible future improvements:

* API integration
* PostgreSQL database
* Docker support
* Kafka streaming
* Airflow orchestration
* Silver and Gold layers
* Dashboard visualization
