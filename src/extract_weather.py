import os
import logging
import requests
import pandas as pd
from datetime import datetime
from dotenv import load_dotenv
from tenacity import retry, stop_after_attempt, wait_exponential

#Log
logging.basicConfig(
    level=logging.INFO, 
    format='%(asctime)s - %(levelname)s - %(message)s'
)

#Variables de entorno
load_dotenv()
API_KEY = os.getenv("OPENWEATHER_API_KEY")

# Si la API falla, reintenta hasta 3 veces. 
# wait_exponential espera 2s, luego 4s, luego 8s.
@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=2, max=10))
def fetch_weather_data(city: str) -> dict:
    """Extrae datos de la API de OpenWeather para una ciudad específica."""
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    
    response = requests.get(url)
    response.raise_for_status() # Lanza un error si el status code no es 200 (OK)
    
    return response.json()

def main():
    # Validar que la API exista
    if not API_KEY:
        logging.error("No se encontró OPENWEATHER_API_KEY en el entorno.")
        return

    # Lista de ciudades estratégicas a monitorear
    cities = ["Incheon", "Lima", "Guangzhou", "Hanoi", "Tokyo"]
    weather_data_list = []

    logging.info("Iniciando extracción de datos meteorológicos...")

    #Proceso de Extracción
    for city in cities:
        try:
            logging.info(f"Consultando datos para: {city}")
            data = fetch_weather_data(city)
            
            # Aplanando el JSON
            weather_record = {
                "city": data["name"],
                "country": data["sys"]["country"],
                "temperature": data["main"]["temp"],
                "humidity": data["main"]["humidity"],
                "weather_condition": data["weather"][0]["main"],
                "extraction_timestamp": datetime.now().isoformat()
            }
            weather_data_list.append(weather_record)
            
        except Exception as e:
            logging.error(f"Fallo al extraer datos de {city} tras varios reintentos. Error: {e}")

    #Guardado en formato Parquet
    if weather_data_list:
        df = pd.DataFrame(weather_data_list)
        os.makedirs("data/raw", exist_ok=True)
        
        file_path = f"data/raw/weather_extracted_{datetime.now().strftime('%Y%m%d_%H%M%S')}.parquet"
        
        df.to_parquet(file_path, engine="pyarrow", index=False)
        logging.info(f"Extracción exitosa. Datos guardados en {file_path}")
    else:
        logging.warning("No se extrajo ningún dato. El archivo Parquet no fue creado.")

if __name__ == "__main__":
    main()