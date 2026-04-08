from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime

with DAG(
    dag_id='ssis_style_etl',
    start_date=datetime(2024,1,1),
    schedule_interval='@daily',
    catchup=False
) as dag:

    ingest = BashOperator(
        task_id='ingest_data',
        bash_command='python /opt/airflow/dags/load_data.py'
    )

    transform = BashOperator(
        task_id='transform_data',
        bash_command='psql postgresql://admin:admin@postgres:5432/dwh -f /opt/airflow/sql/transformation/clean_sales.sql'
    )

    load = BashOperator(
        task_id='load_fact',
        bash_command='psql postgresql://admin:admin@postgres:5432/dwh -f /opt/airflow/sql/warehouse/load_fact.sql'
    )

    ingest >> transform >> load