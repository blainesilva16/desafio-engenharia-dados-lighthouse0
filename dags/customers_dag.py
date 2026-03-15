from datetime import datetime, timedelta
from airflow.decorators import dag, task
from pathlib import Path
import sys
import os

sys.path.insert(0, '/opt/airflow/src')

from extract_data import extract_customers
from load_data import load_customers
from transform_data import data_transformations
from dotenv import load_dotenv

env_path = Path(__file__).resolve().parent.parent / 'config' / '.env'
load_dotenv(env_path)

user = os.getenv('user')
password = os.getenv('password')
database_1 = os.getenv('database_1')
port_1 = os.getenv('port_1')
#host = 'host.docker.internal'
#  host = 'localhost'
host_1 = database_1 # ver se é isso mesmo
database_2 = os.getenv('database_2')
port_2 = os.getenv('port_2')
host_2 = database_2

path_name = Path(__file__).parent.parent / 'data' / 'customers_clean.csv'

@dag(
    dag_id='lighthouse_0_northwind_customers_pipeline',
    default_args={
        'owner': 'airflow',
        'depends_on_past': False,
        'retries': 2,
        'retry_delay': timedelta(minutes=5)
    },
    description='Pipeline ETL - Clientes',
    schedule='0 */1 * * * ',
    start_date=datetime(2026, 3, 15),
    catchup=False,
    tags=['customers', 'etl', 'lighthouse']
)
def customers_pipeline():
    
    @task
    def extract():
        extract_customers(user, password, database_1, port_1, host_1)
        
    @task
    def transform():
        df = data_transformations()
        # df.to_parquet('/opt/airflow/data/temp_data.parquet', index=False)
        
    @task 
    def load():
        # import pandas as pd
        # df = pd.read_parquet('/opt/airflow/data/temp_data.parquet')
        load_customers(user,password,database_2,port_2,host_2,path_name)
        
    extract() >> transform() >> load()

customers_pipeline()  