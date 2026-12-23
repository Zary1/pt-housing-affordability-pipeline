from datetime import datetime,timedelta 
from airflow.sdk import DAG
from airflow.providers.standard.operators.bash import BashOperator
from airflow.providers.standard.operators.python import PythonOperator 

DBT= "cd /opt/airflow/dbt && /home/airflow/dbt_venv/bin/dbt_rent_burden build --profiles-dir ."

def extract():
    from extract_ine import extract_all
    extract_all()

extract()

def load():
    from load_bronze import get_engine, flatten_bronze, load_bronze
    load_bronze(get_engine(), flatten_bronze())
   

with DAG(
    dah_id="pt_rent_burden",
    start_date=datetime(2026, 1, 1),
    schedule="@monthly",
    description="INE API -> bronze (SQL Server) -> silver/gold (dbt)",
    default_args={"retries": 2, "retry_delay": timedelta(minutes=15)},
    tags=["housing", "ine"],
    catchup=False

)as dag:
    extract_task=PythonOperator(task_id="extract_ine", python_callable=extract)
    load_task= PythonOperator(task_id="load_bronze", python_callable=load)
    dbt_task=BashOperator(task_id="dbt_build", bash_command=DBT)

    extract_task >> load_task >> dbt_task