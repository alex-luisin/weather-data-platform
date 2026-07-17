flowchart TD
    %% Fuentes de Datos
    API[OpenWeather API]
    
    %% Almacenamiento y Procesamiento
    subgraph Data Lake [Data Lake - MinIO]
        RAW[Raw: JSON]
        BRONZE[Bronze: Parquet Crudo]
        SILVER[Silver: Parquet Limpio]
    end

    subgraph Procesamiento [Procesamiento - Apache Spark]
        SPARK_1[Limpieza y Tipado]
        SPARK_2[Transformación y Enriquecimiento]
    end

    subgraph Data Warehouse [Data Warehouse - PostgreSQL]
        STAGING[Tablas Staging]
        GOLD[Gold / Marts: Star Schema]
    end

    %% Herramientas de BI y Transformación
    DBT[dbt: Transformación SQL y Testing]
    BI[Metabase: Dashboards de Negocio]

    %% Flujo de Datos
    API -- "Extracción (Python)" --> RAW
    RAW -- "Ingesta" --> BRONZE
    BRONZE --> SPARK_1 --> SILVER
    SILVER --> SPARK_2 --> STAGING
    STAGING -- "Modelado dbt" --> GOLD
    GOLD --> BI

    %% Orquestación y Monitoreo (Afectan a todo)
    AIRFLOW((Apache Airflow\nOrquestador))
    OBSERVABILITY((Prometheus & Grafana\nObservabilidad))