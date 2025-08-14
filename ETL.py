import pandas as pd
from pathlib import Path
from urllib.parse import quote_plus
import DB
from multiprocessing import Pool
from sqlalchemy import create_engine


BASE_DIR = Path(__file__).parent.parent #папка где находится файл с кодом
BASE_XLS_DIR = BASE_DIR / 'src_files' 

def main():
    engine = DB.create_pg_engine()
    for obj in BASE_XLS_DIR.glob('**/*'):
        if obj.is_file():
            try:
                print(obj)
                df = pd.read_excel(obj, engine='openpyxl') 
                # DB.update_from_df(engine, 'shop_customer','region', 'id_customer', df)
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
