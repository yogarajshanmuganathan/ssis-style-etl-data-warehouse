from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.operators.python import PythonOperator
from airflow.providers.postgres.operators.postgres import PostgresOperator
from datetime import datetime, timedelta
from audit_functions import start_audit, end_audit

default_args = {
    'owner': 'data_engineer',
    'retries': 2,
    'retry_delay': timedelta(minutes=5)
}

with DAG(
    dag_id='ssis_style_etl',
    default_args=default_args,
    start_date=datetime(2024,1,1),
    schedule_interval='@daily',
    catchup=False
) as dag:

    start_audit_task = PythonOperator(
        task_id='00_start_audit',
        python_callable=start_audit
    )

    ingest = BashOperator(
        task_id='01_ingest_data',
        bash_command='python /opt/airflow/dags/load_data.py'
    )

    transform = BashOperator(
        task_id='02_transform_data',
        bash_command='psql postgresql://admin:admin@postgres:5432/dwh -f /opt/airflow/sql/transformation/clean_sales.sql'
    )

    load = BashOperator(
        task_id='03_load_fact',
        bash_command='psql postgresql://admin:admin@postgres:5432/dwh -f /opt/airflow/sql/warehouse/load_fact.sql'
    )

    end_audit_task = PythonOperator(
        task_id='04_end_audit',
        python_callable=end_audit
    )

    start_audit_task >> ingest >> transform >> load >> end_audit_task