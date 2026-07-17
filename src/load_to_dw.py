import os
import pandas as pd
from sqlalchemy import create_engine

def main():
    print("Iniciando carga al Data Warehouse (PostgreSQL)...")

    silver_path = "data/silver/weather_silver.parquet"
    
    if not os.path.exists(silver_path):
        print("Error: No se encontró la capa Silver. Ejecuta Spark primero.")
        return

    # Leer el Parquet
    print("Leyendo datos de la capa Silver...")
    df_silver = pd.read_parquet(silver_path)

    # Conexión a PostgreSQL
    db_url = 'postgresql+psycopg2://airflow:airflow@postgres:5432/airflow'
    engine = create_engine(db_url)

    # Cargar los datos a la base de datos
    print("Inyectando datos en la tabla 'staging_weather'...")
    df_silver.to_sql('staging_weather', engine, if_exists='replace', index=False)

    print(f"Carga exitosa: {len(df_silver)} registros listos para dbt.")

if __name__ == '__main__':
    main()