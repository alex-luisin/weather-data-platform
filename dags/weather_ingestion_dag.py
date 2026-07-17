from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime, timedelta

default_args = {
    'owner': 'data_engineer',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=1),
}

#Definición del DAG
with DAG(
    dag_id='weather_data_ingestion',
    default_args=default_args,
    description='Extrae datos de OpenWeather y los guarda en MinIO/Local',
    schedule_interval='@daily',
    start_date=datetime(2024, 1, 1), #cuando empieza a contar
    catchup=False,
    tags=['weather', 'bronze_layer'],
) as dag:

    # Definición de la Tarea
    run_extraction = BashOperator(
        task_id='extract_weather_api_to_raw',
        bash_command='cd /opt/airflow && pip install requests pandas pyarrow tenacity python-dotenv && python src/extract_weather.py'
    )
