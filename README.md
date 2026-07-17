# 🌤️ Modern Data Stack: Weather Data Platform End-to-End

Proyecto de prueba. Extrae datos climáticos mediante una API REST, los procesa en un Data Lake utilizando Spark, y los transforma en un Data Warehouse (PostgreSQL) aplicando modelado dimensional con dbt, todo orquestado mediante Apache Airflow.

## 🏗️ Arquitectura del Proyecto

El flujo de datos sigue una arquitectura de capas (Medallion Architecture):
1. **Extracción (Capa Raw):** Ingesta de datos desde la API de OpenWeatherMap usando Python y guardado en formato Parquet.
2. **Procesamiento (Capa Silver/Gold):** Limpieza, particionado y agregación de datos distribuidos usando Apache Spark (PySpark).
3. **Carga (Data Warehouse):** Inyección de los datos procesados en PostgreSQL.
4. **Transformación (Data Marts):** Modelado y linaje de datos ejecutado con dbt (Data Build Tool).
5. **Orquestación:** Apache Airflow automatiza y monitorea la ejecución diaria del pipeline.
6. **Visualización:** Dashboards interactivos conectados en tiempo real mediante Metabase.

![Arquitectura del Pipeline](assets/arquitectura.png)

## 🛠️ Tecnologías Utilizadas

* **Lenguaje:** Python, SQL
* **Infraestructura:** Docker & Docker Compose
* **Orquestación:** Apache Airflow
* **Procesamiento Big Data:** Apache Spark (PySpark)
* **Almacenamiento (Data Lake):** Formato columnar Parquet
* **Data Warehouse:** PostgreSQL
* **Transformación y Modelado:** dbt (Data Build Tool)
* **BI / Visualización:** Metabase

## 🚀 Demostración Visual

### 1. Orquestación Automatizada (Airflow)
El pipeline completo se ejecuta de forma secuencial y tolerante a fallos.
![Airflow DAG](assets/airflow_dag.png)

### 2. Linaje de Datos (dbt Docs)
Transformaciones SQL modularizadas y documentadas automáticamente.

### 3. Dashboard Analítico (Metabase)
Visualización final entregada al usuario de negocio.