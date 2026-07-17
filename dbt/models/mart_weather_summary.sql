{{ config(materialized='table') }}

WITH source_data AS (
    SELECT * FROM {{ source('raw_data', 'staging_weather') }}
)

SELECT
    country,
    city,
    ROUND(MAX(temperature)::numeric, 2) AS max_temperature,
    ROUND(AVG(humidity)::numeric, 2) AS avg_humidity,
    COUNT(*) AS total_records,
    MAX(processed_timestamp) AS last_updated
FROM source_data
GROUP BY country, city
ORDER BY country, city