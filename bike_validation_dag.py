from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

from pipeline import load_data, validate_data

with DAG(
    dag_id="bike_validation_pipeline",
    start_date=datetime(2026, 1, 1),
    schedule=None,
    catchup=False
) as dag:

    load_task = PythonOperator(
        task_id="load_data",
        python_callable=load_data
    )

    validate_task = PythonOperator(
        task_id="validate_data",
        python_callable=validate_data
    )

    load_task >> validate_task