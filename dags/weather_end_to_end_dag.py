from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime, timedelta

default_args = {
    'owner': 'data_engineer',
    'depends_on_past': False,
    'start_date': datetime(2026, 1, 1),
    'retries': 1,
    'retry_delay': timedelta(minutes=2),
}

with DAG(
    'weather_pipeline_end_to_end',
    default_args=default_args,
    schedule_interval='@daily',
    catchup=False,
    description='Pipeline completo: Ingesta -> Lake -> DW -> dbt',
    tags=['weather', 'production']
) as dag:

    # 1. Extracción (API -> Data Lake Capa Raw)
    extract_task = BashOperator(
        task_id='1_extract_to_raw',
        bash_command='cd /opt/airflow && pip install requests pandas pyarrow tenacity python-dotenv && python src/extract_weather.py'
    )

    # 2. Procesamiento (En producción esto enviaría la orden a Databricks o AWS EMR)
    process_task = BashOperator(
        task_id='2_process_spark_cluster',
        bash_command='echo "Enviando trabajo a clúster externo de Spark..." && sleep 5 && echo "Procesamiento Silver/Gold terminado exitosamente."'
    )

    # 3. Carga al Data Warehouse (Data Lake -> PostgreSQL)
    load_task = BashOperator(
        task_id='3_load_silver_to_postgres',
        bash_command='cd /opt/airflow && pip install pandas pyarrow SQLAlchemy psycopg2-binary && python src/load_to_dw.py'
    )

    # 4. Transformación Analítica (dbt)
    dbt_task = BashOperator(
        task_id='4_dbt_run_marts',
        bash_command='''
            python -m venv /tmp/dbt_venv && \
            source /tmp/dbt_venv/bin/activate && \
            pip install --no-cache-dir dbt-postgres && \
            cd /opt/airflow/dbt && \
            dbt run --profiles-dir . --project-dir .
        '''
    )

    # Definir el Grafo Acíclico Dirigido (Dependencias y Orden)
    extract_task >> process_task >> load_task >> dbt_task