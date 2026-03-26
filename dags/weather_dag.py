from datetime import datetime, timedelta
from airflow.decorators import dag, task
from pathlib import Path
import sys, os

# ✅ caminho correto
sys.path.insert(0, '/opt/airflow/src')

from extract_data import extract_data
from load_data import load_weather_data
from transform_data import data_transformations
from dotenv import load_dotenv

# ✅ caminho correto
env_path = Path('/opt/airflow/config/.env')
load_dotenv(env_path)

API_KEY = os.getenv('API_KEY')
url = f'http://api.openweathermap.org/data/2.5/weather?q=Sao Paulo,BR&units=metric&appid={API_KEY}'


@dag(
    dag_id='weather_dag',
    default_args={
        'owner': 'airflow',
        'depends_on_past': False,
        'retries': 2,
        'retry_delay': timedelta(minutes=5)
    },
    description='Pipeline de ETL para dados meteorológicos de São Paulo',
    schedule='0 */1 * * *',
    start_date=datetime(2024, 1, 1),
    catchup=False,
    tags=['weather', 'ETL']
)
def weather_etl_pipeline():

    @task()
    def extract():
        return extract_data(url)

    @task()
    def transform(data):
        df = data_transformations(data)
        file_path = '/opt/airflow/data/sp_weather.parquet'  # ✅ corrigido
        df.to_parquet(file_path, index=False)
        return file_path

    @task()
    def load(file_path):
        import pandas as pd
        df = pd.read_parquet(file_path)
        load_weather_data(df, 'sp_weather')

    data = extract()
    file_path = transform(data)
    load(file_path)


weather_etl_pipeline()