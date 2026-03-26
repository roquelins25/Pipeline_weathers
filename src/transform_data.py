import pandas as pd
import json
from pathlib import Path

import logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

path_name = Path(__file__).parent.parent / 'data' / 'weather_data.json'

columns_names_to_drop = ['weather', 'weather_icon', 'sys.type']

columns_names_to_rename = {
        "dt": "dt",
        "name": "city_name",
        "cod" : "cod",
        "coord.lon": "longitude",
        "coord.lat": "latitude",
        "main.temp": "temperature",
        "main.feels_like": "feels_like",
        "main.temp_min": "temp_min",
        "main.temp_max": "temp_max",
        "main.pressure": "pressure",
        "main.humidity": "humidity",
        "main.sea_level": "sea_level",
        "wind.speed": "wind_speed",
        "wind.deg": "wind_deg",
        "wind.gust": "wind_gust",
        "clouds.all": "clouds",
        "sys.type": "sys_type",
        "sys.id": "sys_id",
        "sys.country": "country",
        "sys.sunrise": "sunrise",
        "sys.sunset": "sunset"
        }

columns_to_normalize_datetime = ['dt','sunrise', 'sunset']


#Função para criar o DataFrame a partir do arquivo JSON
def create_dataframe(path_name:str) -> pd.DataFrame:
    logging.info(f"Creating DataFrame from file: {path_name}")

    path = path_name

    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")
        
    with open(path, encoding='utf-8') as f:
        data = json.load(f)

    df = pd.json_normalize(data)

    logging.info(f"\n ✅ DataFrame created successfully with shape: {len(df)} rows and {len(df.columns)} columns")

    return df

#Função para normalizar as colunas do campo 'weather' e concatenar com o DataFrame original
def normalize_weather_columsn(df:pd.DataFrame) -> pd.DataFrame:
    
    df_weather = pd.json_normalize(df['weather'].apply(lambda x: x[0] ))
    
    # Renomear as colunas para evitar conflitos
    df_weather = df_weather.rename(columns={
        'id': 'weather_id',
        'main': 'weather_main',
        'description': 'weather_description',
        'icon': 'weather_icon'
    })

    df = pd.concat( [df, df_weather], axis=1)

    logging.info(f"\n ✅ Weather columns normalized successfully. New shape: {len(df)} rows and {len(df.columns)} columns")

    return df

#Função para dropar as colunas desnecessárias do DataFrame
def drop_columns( df:pd.DataFrame, columns_names:list[str] ) -> pd.DataFrame:
    logging.info(f"Dropping columns: {columns_names}")

    df = df.drop(columns=columns_names)

    logging.info(f"\n ✅ Columns dropped successfully. New shape: {len(df)} rows and {len(df.columns)} columns")

    return df

#Função para renomear as colunas do DataFrame
def rename_columns(df:pd.DataFrame, columns_names:dict[str, str]) -> pd.DataFrame:
    logging.info(f"Renaming columns: {columns_names}")
    
    df = df.rename(columns=columns_names)

    logging.info(f"\n ✅ Columns renamed successfully. New shape: {len(df)} rows and {len(df.columns)} columns")

    return df

#Função para normalizar as colunas de data e hora do DataFrame
def normalize_data_column(df:pd.DataFrame, columns_names:list[str]) -> pd.DataFrame:
    
    logging.info(f"Normalizing data columns: {columns_names}")

    for name in columns_names:
        df[name] = pd.to_datetime(df[name], unit='s', utc=True).dt.tz_convert('America/Sao_Paulo')

    logging.info(f"\n ✅Data columns normalized successfully. New shape: {len(df)} rows and {len(df.columns)} columns")

    return df


def data_transformations(data):
    print("Starting data transformations...")
    
    import pandas as pd
    
    df = pd.json_normalize(data)

    df = normalize_weather_columsn(df)
    df = drop_columns(df, columns_names_to_drop)
    df = rename_columns(df, columns_names_to_rename)
    df = normalize_data_column(df, columns_to_normalize_datetime)

    logging.info(f"\n ✅ Data transformations completed successfully. Final shape: {len(df)} rows and {len(df.columns)} columns")
    
    return df