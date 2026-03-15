import pandas as pd
from pathlib import Path
import json

import logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

path_name = Path(__file__).parent.parent / 'data' / 'customers_raw.json'
columns_names_to_drop = ['fax', 'region']

def create_dataframe(path_name:str) -> pd.DataFrame:
    logging.info("\n→ Criando DataFrame do arquivo JSON...")
    path = path_name
    
    if not path.exists():
        raise FileNotFoundError(f"\nArquivo não encontrado: {path}")
        
    with open(path) as f:
        data = json.load(f)
        
    df = pd.json_normalize(data)
    
    logging.info(f"\n✅ DataFrame criado com {len(df)} linha(s)")
    return df


def drop_columns(df: pd.DataFrame, columns_names:list[str]) -> pd.DataFrame:
    logging.info(f"\n→ Removendo colunas: {columns_names}")
    df = df.drop(columns=columns_names)
    logging.info(f"\n✅ Colunas removidas - {len(df.columns)} colunas restantes")
    return df 

def save_clean_df(df: pd.DataFrame, path:str) -> pd.DataFrame:
    logging.info(f"\n→ Salvando DataFrame em um arquivo CSV...")
    df = df.drop_duplicates()  
    df.to_csv(path, index=False)
    logging.info("\n✅ Arquivo CSV salvo.\n")
    return df

def data_transformations():
    logging.info("\n→ Iniciando transformações")
    df = create_dataframe(path_name)
    df = drop_columns(df, columns_names_to_drop)
    logging.info("\n✅ Transformações concluídas.\n")
    df = save_clean_df(df, 'data/customers_clean.csv')

    return df

# data_transformations() 