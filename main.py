'''from src.extract_data import extract_data  
from src.load_data import load_weather_data
from src.transform_data import data_transformations

import os
from pathlib import Path
from dotenv import load_dotenv

import logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

env_path = Path(__file__).parent / 'config' / '.env'
load_dotenv(env_path)

API_KEY = os.getenv('API_KEY')

url = f'http://api.openweathermap.org/data/2.5/weather?q=Sao Paulo,BR&units=metric&appid={API_KEY}'
table_name = 'sp_weather'

def pipeline():
    try:
        logging.info("🟢 ETAPA 1:Starting the ETL pipeline for weather data")
        extract_data(url)

        logging.info("🟢 ETAPA 2: Transforming the extracted data")
        df = data_transformations()

        logging.info("🟢 ETAPA 3: Loading the transformed data into the database")
        load_weather_data(df, table_name)

        print("\n" + "="*60 + "\n")
        print("👌 ETL pipeline completed successfully!")
        print("\n" + "="*60 + "\n")


    except Exception as e:
        logging.error(f"❌ ERROR: An error occurred during the ETL pipeline: {e}")
        import traceback
        traceback.print_exc()

pipeline()'''