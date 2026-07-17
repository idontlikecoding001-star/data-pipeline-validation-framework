# Data Pipeline Validation Framework

## Overview

This project implements an ETL (Extract, Transform, Load) pipeline with automated data quality validation checks using Python, Pandas, SQLAlchemy, and PostgreSQL (Neon).

The pipeline extracts data from a CSV dataset, performs transformations, loads the processed data into a PostgreSQL database, and validates data quality through automated checks.

---

## Architecture

```text
Bike Prices CSV
        ↓
Extract (Pandas)
        ↓
Transform
(Bikes_Age, Depreciation)
        ↓
Load
(PostgreSQL - Neon)
        ↓
Validation Framework
 ├─ Row Count Check
 ├─ Null Value Check
 └─ Duplicate Record Check
```

---

## Features

### ETL Pipeline

- Extracts data from CSV files
- Performs data cleaning and transformation
- Loads processed data into PostgreSQL

### Data Transformations

- Calculates bike age from manufacturing year
- Calculates depreciation using selling price and ex-showroom price
- Cleans column names and prepares data for storage

### Data Validation Checks

#### Row Count Validation
Ensures the number of records loaded into the database matches the source dataset.

#### Null Value Validation
Detects missing values in the loaded dataset.

#### Duplicate Record Validation
Detects duplicate records present in the database.

---

## Tech Stack

- Python
- Pandas
- SQLAlchemy
- PostgreSQL (Neon)
- Git & GitHub

---

## Project Structure

```text
data-pipeline-validation-framework/

├── pipeline.py
├── Bike Prices.csv
├── requirements.txt
├── README.md
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/data-pipeline-validation-framework.git
```

Move into the project directory:

```bash
cd data-pipeline-validation-framework
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate virtual environment:

### Windows

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Database Configuration

Update the PostgreSQL connection string inside:

```python
DATABASE_URL = "YOUR_DATABASE_CONNECTION_STRING"
```

The project uses Neon PostgreSQL as the cloud database.

---

## Running the Pipeline

Execute:

```bash
python pipeline.py
```

Expected Output:

```text
Pipeline file executed
Data Loaded Successfully

Row Count: PASS
Null Check: FAIL
Duplicate Check: FAIL

Pipeline Completed Successfully
```

---

## Validation Results

Current dataset validation:

| Validation Check | Status |
|-----------------|---------|
| Row Count Check | PASS |
| Null Value Check | FAIL |
| Duplicate Check | FAIL |

The framework successfully identifies data quality issues in the source dataset.

---

## Future Improvements

- Apache Airflow Integration
- Docker Containerization
- Automated Scheduling
- Additional Data Quality Rules
- Logging Framework
- Unit Testing

---

## Author

Pursharth Makhnotra

B.Tech (ECSE) | KIIT University

Aspiring Data Engineer
