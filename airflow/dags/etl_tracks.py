from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.providers.postgres.operators.postgres import PostgresOperator
from datetime import datetime, timedelta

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

    start_audit = PostgresOperator(
        task_id='00_start_audit',
        postgres_conn_id='postgres_dwh',
        sql="""
            INSERT INTO audit.etl_audit (pipeline_name, start_time, end_time, status, record_count)
            VALUES ('ssis', NOW(), NULL, 'STARTED', 0);
        """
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

    end_audit = PostgresOperator(
        task_id='04_end_audit',
        postgres_conn_id='postgres_dwh',
        sql="""
            UPDATE audit.etl_audit 
            SET end_time = NOW(), status = 'COMPLETED'
            WHERE pipeline_name = 'ssis' 
              AND DATE(start_time) = CURRENT_DATE
              AND status = 'STARTED'
            ORDER BY start_time DESC 
            LIMIT 1;
        """
    )

    start_audit >> ingest >> transform >> load >> end_audit