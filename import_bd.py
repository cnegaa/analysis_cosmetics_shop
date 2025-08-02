import pandas as pd
from pathlib import Path

from multiprocessing import Pool

from sqlalchemy import create_engine


BASE_DIR = Path(__file__).parent #папка где находится файл с кодом
BASE_XLS_DIR = BASE_DIR / 'src_files' 
from urllib.parse import quote_plus

user = "postgres"
password = quote_plus("3ieroc01")  # экранирует символы
host = "localhost"
port = "5432"
db = "cosmetics_shop"

engine = create_engine(f"postgresql+psycopg2://{user}:{password}@{host}:{port}/{db}", client_encoding='utf-8')


def main():
    for obj in BASE_XLS_DIR .glob('**/*'):
        if obj.is_file():
            try:
                df = pd.read_excel(obj, engine='openpyxl') 
                # print(df)
                # sql = df.to_sql('shop_customer', con=engine, if_exists='append', chunksize=100000, index= False) # писать в БД
                # sql = df.to_sql('shop_order', con=engine, if_exists='append', chunksize=100000, index= False) # писать в БД
                # sql = df.to_sql('shop_orderitem', con=engine, if_exists='append', chunksize=100000, index= False) # писать в БД
                # sql = df.to_sql('shop_product', con=engine, if_exists='append', chunksize=100000, index= False) # писать в БД
                # sql = df.to_sql('shop_productcategory', con=engine, if_exists='append', chunksize=100000, index= False) # писать в БД
            except Exception as exc:
                print(f'Skip {obj.name}: {exc}')
                # raise exc
if __name__ == '__main__':
    main()
