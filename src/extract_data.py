from pathlib import Path
import pandas as pd
from sqlalchemy import create_engine
import json

import logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')


def extract_customers(user:str,password:str,db:str,port:str,host:str):

    try: 
        logging.info(f"\n→ Conectando em {host}:{port}/{db}...")
        engine = create_engine(
            f"postgresql+psycopg2://{user}:{password}@{host}:{port}/{db}"
        )
        logging.info(f"\n✅ Conexão estabelecida com o banco de dados {db}.")
    except:
        logging.error(f"\nErro na conexão com o banco de dados {db}.")
        return []
    
    try:
        query = "SELECT * FROM customers"
        df = pd.read_sql(query, engine)
        if df.empty:
            logging.warning("Nenhum dado retornado pela query.")
            return []
        logging.info("✅ Dados extraídos da tabela.")
    except Exception as e:
        logging.error(f"Erro na extração dos dados: {e}")
        return []

    try: 
        df = pd.read_sql(query, engine)
        output_path = 'data/customers_raw.json'
        output_dir = Path(output_path).parent
        output_dir.mkdir(parents=True, exist_ok=True)
        
        with open(output_path, 'w') as f:
            json.dump(df.to_dict(orient='records'), f, indent=4)
        
        logging.info(f"\n✅ Arquivo salvo em {output_path}")  
    
    except:
        logging.error("\nErro no salvamento dos dados.")
        return []
    
    return query

# extract_customers(user, password, database, port, host)