from sqlalchemy import create_engine
from datetime import datetime

def start_audit():
    """Log the start of ETL pipeline execution"""
    engine = create_engine("postgresql://admin:admin@postgres:5432/dwh")
    conn = engine.connect()

    conn.execute("""
        INSERT INTO audit.etl_audit (job_name, start_time, status, row_count)
        VALUES ('ssis_style_etl', NOW(), 'STARTED', 0);
    """)

    conn.close()

def end_audit():
    """Log the completion of ETL pipeline execution"""
    engine = create_engine("postgresql://admin:admin@postgres:5432/dwh")
    conn = engine.connect()

    # Update the most recent STARTED record for this job
    conn.execute("""
        UPDATE audit.etl_audit
        SET status = 'COMPLETED'
        WHERE job_name = 'ssis_style_etl'
          AND status = 'STARTED'
          AND start_time = (
              SELECT MAX(start_time)
              FROM audit.etl_audit
              WHERE job_name = 'ssis_style_etl' AND status = 'STARTED'
          );
    """)

    conn.close()