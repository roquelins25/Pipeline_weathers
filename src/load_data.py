from sqlalchemy import create_engine
from urllib.parse import quote_plus
import os
from pathlib import Path
import pandas as pd
from dotenv import load_dotenv

import logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s') 


env_path = Path(__file__).parent.parent / 'config' / '.env'
load_dotenv(env_path, encoding='utf-8')

user = os.getenv('DB_USER')
password = os.getenv('DB_PASSWORD')
database = os.getenv('DB_DATABASE')    

host = 'host.docker.internal'  # Use 'host.docker.internal' para acessar o host a partir do container Docker

def clean_string(s):
    return s.encode('latin1').decode('utf-8') if isinstance(s, str) else s

user = clean_string(user)
password = clean_string(password)
database = clean_string(database)

#criação da engine de conexão com o banco de dados
def get_engine():
    logging.info(f"Creating database engine for user: {user} and database: {database}")
    
    return create_engine(
        f"postgresql+psycopg2://{user}:{quote_plus(password)}@{host}:5432/{database}",
        connect_args={"client_encoding": "utf8"}
    )


engine = get_engine()


def load_weather_data(df, table_name:str):
    df.to_sql(
        name = table_name,
        con = engine,
        if_exists = 'append',
        index = False
    )

    logging.info(f"Data loaded successfully into table: {table_name}")

    df_check = pd.read_sql(f"SELECT * FROM {table_name}", con=engine)
    logging.info(f"\n Data loaded into table {table_name} has shape: {len(df_check)} rows and {len(df_check.columns)} columns")