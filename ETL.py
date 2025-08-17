import pandas as pd
from pathlib import Path
from urllib.parse import quote_plus
import db
from multiprocessing import Pool
from sqlalchemy import create_engine

BASE_DIR = Path(__file__).parent #папка где находится файл с кодом
BASE_XLS_DIR = BASE_DIR / 'src_files' 
CONFIG_JSON = BASE_DIR / 'config.json'


def main():
    engine = db.create_pg_engine(CONFIG_JSON)
    for obj in BASE_XLS_DIR.glob('**/*'):
        if obj.is_file():
            try:
                df = pd.read_excel(obj, engine='openpyxl') 
                name_file = obj.stem
                print(f'Открываю файл для загрузки {name_file}')
                # DB.update_from_df(engine, 'shop_customer','region', 'id_customer', df) Если нужно дополнить таблицу колонками
                sql = df.to_sql(f'{name_file}', con=engine, if_exists='append', chunksize=100000, index= False) # писать в БД
                print(f'Загрузил файл {name_file}')
            except Exception as exc:
                print(f'Ошибка {obj.name}: {exc}')



if __name__ == '__main__':
    main()
