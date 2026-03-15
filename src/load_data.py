from sqlalchemy import create_engine, text
from urllib.parse import quote_plus
import os
from pathlib import Path
import pandas as pd
from dotenv import load_dotenv

import logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

env_path = Path(__file__).resolve().parent.parent / 'config' / '.env'
load_dotenv(env_path)

user = os.getenv('user')
password = os.getenv('password')
database = os.getenv('database_2')
#host = 'host.docker.internal'
# host = 'localhost'
host = database # ver se é isso mesmo
port = os.getenv('port_2')

path_name = Path(__file__).parent.parent / 'data' / 'customers_clean.csv'

def load_customers(user:str,password:str,db:str,port:str,host:str,path:str):

    try: 
        logging.info(f"\n→ Conectando em {host}:{port}/{db}...")
        engine = create_engine(
            f"postgresql://{user}:{password}@{host}:{port}/{db}"
        )
        logging.info(f"\n✅ Conexão estabelecida com o banco de dados {db}.")

    except:
        logging.error(f"\nErro na conexão com o banco de dados {db}.")
        return []

    df = pd.read_csv(path)

    try: 
        logging.info(f"\n→ Criando tabela no {db}...")
        df.to_sql(
            "customers",
            engine,
            if_exists="append",
            index=False
        )
        logging.info(f"\n✅ Dados carregados com sucesso em {db}.")
    
    except:
        logging.error(f"\nErro no carregamento dos dados {db}.")
        return []

# load_customers(user,password,database,port,host,path_name)