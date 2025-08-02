import pandas as pd
import numpy as np
import sqlalchemy
import matplotlib.pyplot as plt
 
# Создаем подключение к БД cosmetics_shop
engine = sqlalchemy.create_engine('postgresql://postgres:3ieroc01@localhost/cosmetics_shop')

# Функция для классификации по возрасту
def create_category_age(age):
    '''
    Определяет категорию в соответствии с возрастом клиента клиента
    Типы категории
     - категория от 14 до 25
     - категория от 25 до 35
     - категория от 35 до 45
     - категория от 45
 
    Parameters
    ----------
    age - Возраст клиента

    Returns
    -------
    Категория возраста клиента
    '''
    if 14 <= age < 25:
        return 'категория от 14 до 25'
    elif 25 <= age < 35:
        return 'категория от 25 до 35'
    elif 35 <= age < 45:
        return 'категория от 35 до 45'
    elif age >= 45:
        return 'категория от 45'
    else:
        return 'возраст меньше 14'  # если возраст меньше 14 или некорректный

# Кагортный анализ аудитории
    # Определим:
    # 1.Распределение аудитории по категории  возраста
    # 2.Распределение аудитории по половому признаку
    # 3.Распределение аудитории по регионам

# SQL запрос - для импорта таблицы shop_customer
sql_shop_customer = 'select * from shop_customer'

# Импортируем данные в DataFrame
df_shop_customer = pd.read_sql_query(sql_shop_customer, engine)

# 1. Наиболее многочисленная аудитория
df_shop_customer['category_age'] = df_shop_customer['age_customer'].apply(create_category_age)
category_age = df_shop_customer.groupby('category_age').size().reset_index(name='count_customers')
# print(category_age)

# fig, ax = plt.subplots()
# x = category_age['category_age']
# y = category_age['count_customers']
# bar_labels = ['red', 'blue', 'green', 'orange']
# bar_colors = ['tab:red', 'tab:blue', 'tab:green', 'tab:orange']

# ax.bar(x, y, label=bar_labels, color=bar_colors)

# ax.set_ylabel('Колличество клиентов в категории')
# ax.set_title('Распределение категори клиентов по возрасту')
# ax.legend(title='Легенда')

# plt.show()

# 2. Распределение аудитории по половому признаку
category_gender = df_shop_customer.groupby('gender').size().reset_index(name='count_customers')
# print(category_gender)
# Pie chart, where the slices will be ordered and plotted counter-clockwise:
x = category_gender['gender']
y = category_gender['count_customers']

plt.pie(y, labels=x)
plt.pie(y, labels=x, autopct='%1.1f%%')
plt.title("Распределение аудитории по половому признаку")
plt.show()


# 3. Распределение аудитории по регионам
category_city = df_shop_customer.groupby('city').size().reset_index(name='count_customers')
# print(category_city)

# Финансовый анализ
    # Определим:
    # 1.Прибыль компании
    # 2.Наиболее прибыльную аудиторию
    # 3.Средний чек каждой аудитории

# SQL запрос - для импорта таблицы shop_order
sql_shop_order = 'select * from shop_order'

# SQL запрос - для импорта таблицы shop_orderitem
sql_shop_orderitem = 'select * from shop_orderitem'

# SQL запрос - для импорта таблицы shop_product
sql_shop_product = 'select * from shop_product'

# Импортируем данные в DataFrame
df_shop_order = pd.read_sql_query(sql_shop_order, engine)
df_shop_orderitem = pd.read_sql_query(sql_shop_orderitem, engine)
df_shop_product = pd.read_sql_query(sql_shop_product, engine)


df_merged = (
    df_shop_order
    .merge(df_shop_customer[['id_customer','category_age', 'city', 'gender']], on='id_customer', how='inner')
    .merge(df_shop_orderitem[['id_order','quantity', 'id_product']] , on='id_order', how='inner')
    .merge(df_shop_product[['id_product','price']], on='id_product', how='inner')
    )

df_merged['revenue'] = df_merged['quantity'] * df_merged['price']
# df_category_gender_revenue = df_merged.groupby(['category_age', 'city']).agg(
df_category_gender_revenue = df_merged.groupby('category_age').agg(
    count_order =('id_order', 'nunique'),
    total_revenue=('revenue', 'sum')
).reset_index()


df_category_gender_revenue['avg_sum_order'] = df_category_gender_revenue['total_revenue'] / df_category_gender_revenue['count_order']
# print(df_category_gender_revenue)

# Возвращаемость аудитории
# Определим категори 
    # churned — были в Q1, не пришли в Q2
    # returned — были в Q1 и вернулись в Q2
    # new — не было в Q1, но пришли в Q2
df_merged['created_order'] = pd.to_datetime(df_merged['created_order'])

df_quarter_1 = df_merged[(df_merged['created_order'] >= '2025-01-01') & (df_merged['created_order'] < '2025-04-01')]
df_quarter_2 = df_merged[(df_merged['created_order'] >= '2025-04-01') & (df_merged['created_order'] < '2025-07-01')]

quarter_1 = set(df_quarter_1['id_customer'].unique())
quarter_2 = set(df_quarter_2['id_customer'].unique())

# Классификация
returned_set = set(quarter_1 & quarter_2)
churned_set = set(quarter_1 - quarter_2)
new_set = set(quarter_2 - quarter_1)


# Функция для определения категории
def get_return_category(row):
    cid = row['id_customer']
    if cid in returned_set:
        return 'returned_customers'
    elif cid in churned_set:
        return 'churned_customers'
    elif cid in new_set:
        return 'new_customers'
    else:
        return None  # или 'other'

# Применяем к DataFrame
df_merged['return_category'] = df_merged.apply(get_return_category, axis=1)


summary = df_merged.groupby(['category_age', 'return_category']).agg(
    total_revenue=('revenue', 'sum'),        # Общая выручка по группе
    total_orders=('id_order', 'count'),      # Общее количество заказов
    unique_customers=('id_customer', 'nunique')  # Количество уникальных клиентов
).reset_index()

# Средний чек — сколько в среднем выручки приносит один заказ
summary['avg_revenue_per_order'] = summary['total_revenue'] / summary['total_orders']

# Средняя корзина — сколько в среднем выручки приходится на одного клиента
summary['avg_basket_per_customer'] = summary['total_revenue'] / summary['unique_customers']

# Среднее количество заказов на одного клиента в группе
summary['orders_per_customer'] = summary['total_orders'] / summary['unique_customers']
summary = summary.round(2)
# print(summary)