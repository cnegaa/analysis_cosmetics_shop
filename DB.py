import pandas as pd
import sqlalchemy
import json


# Создаем подключение к БД cosmetics_shop
def create_pg_engine(config_path):
    '''
    Подключается к БД
    Parameters
    ----------
    config_path - Путь до config.json, с данными для подключения

    Returns
    -------
    engine  
    '''

    with open(config_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    # Получаем имя БД и пароль
    user = data['user']
    password = data['password']
    host = data['host']
    port = data['port']
    name_bd = data['name_db']

    return sqlalchemy.create_engine(f'postgresql://{user}:{password}@{host}/{name_bd}')


def load_from_table(engine, table_name):
    '''
    Читает таблицы из БД 
    Parameters
    ----------
    engine - Подключение к ДБ
    table_name - Имя импортируемой таблицы

    Returns
    -------
    df_cosmetics_shop - Импортируемая таблица в DF
    '''
    sql_cosmetics_shop = f'select * from {table_name}'
    df_cosmetics_shop = pd.read_sql_query(sql_cosmetics_shop, engine)
    return df_cosmetics_shop


def update_from_df(engine, table_name, col_name, id_col, df):
    '''
    Обновляет данные в таблице
    Parameters
    ----------
    engine - Подключение к ДБ
    table_name - Имя импортируемой таблицы
    col_name - Имя обновляемой колонки
    id_col - ID по колторому будем обновлять
    df - Данные которыми нужно обновить таблицу

    Returns
    -------
    -
    '''
    # Заливаем датафрейм во временную таблицу
    df.to_sql('tmp_update', engine, if_exists='replace', index=False)

    # Обновляем данные в основной таблице по ключу
    with engine.begin() as conn:
        result = conn.execute(sqlalchemy.text(f'''
            UPDATE {table_name} AS t
            SET {col_name} = tmp.{col_name}
            FROM tmp_update AS tmp
            WHERE t.{id_col} = tmp.{id_col}
        '''))

    # Удаляем временную таблицу
    with engine.begin() as conn:
        conn.execute(sqlalchemy.text('DROP TABLE tmp_update'))
