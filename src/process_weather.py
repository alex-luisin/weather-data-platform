import os
import glob
from pyspark.sql import SparkSession
import pyspark.sql.functions as F

hadoop_dir = os.path.join(os.getcwd(), 'hadoop')
hadoop_bin = os.path.join(hadoop_dir, 'bin')
os.environ['HADOOP_HOME'] = hadoop_dir
os.environ['PATH'] = hadoop_bin + os.pathsep + os.environ.get('PATH', '')

def main():
    # sesión de Spark
    spark = SparkSession.builder \
        .appName("Weather_Bronze_to_Gold") \
        .master("local[*]") \
        .getOrCreate()
    
    spark.sparkContext.setLogLevel("WARN")
    print("Iniciando procesamiento con PySpark...")

    list_of_files = glob.glob('data\\raw\\*.parquet')
    if not list_of_files:
        print("No hay archivos en la capa raw para procesar.")
        return
    latest_file = max(list_of_files, key=os.path.getctime)
    
    print(f"Leyendo archivo: {latest_file}")
    
    df_raw = spark.read.parquet(latest_file)

    # Transformación SILVER (Limpieza y Estandarización)
    # Eliminamos duplicados, filtramos filas donde la ciudad sea nula
    # Agregamos una columna con la fecha y hora exacta del procesamiento
    df_silver = df_raw.dropDuplicates() \
                      .filter(F.col("city").isNotNull()) \
                      .withColumn("processed_timestamp", F.current_timestamp())

    os.makedirs("data/silver", exist_ok=True)
    os.makedirs("data/gold", exist_ok=True)

    df_silver.write.mode("overwrite").parquet("data/silver/weather_silver.parquet")
    print("Capa Silver guardada exitosamente.")
    
    # GOLD
    df_gold = df_silver.groupBy("country", "city") \
                       .agg(
                           F.round(F.max("temperature"), 2).alias("max_temperature"),
                           F.round(F.avg("humidity"), 2).alias("avg_humidity")
                       )

    df_gold.write.mode("overwrite").parquet("data/gold/weather_gold.parquet")
    print("Capa Gold guardada exitosamente.")

    spark.stop()

if __name__ == "__main__":
    main()