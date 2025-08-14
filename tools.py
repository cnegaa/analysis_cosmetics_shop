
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

# Функция для определения категории клиента
def create_category_retention(id_customer, start_period, end_period):
    '''
    Определяет категорию клиента в зависимости от того когда он делал заказ
 
    Parameters
    ----------
    id_customer - ID клиента
    start_period - массив клиентов которые делали заказ в начале периода
    end_period - массив клиентов которые делали заказ в конце периода

    Returns
    -------
    категория клиента

    returned - Клиент который сделал заказ в начале и конце периода
    churned - Клиент который делал заказ только в начале периода
    new - Клиент который сделал заказ только в конце периода
    '''    
    # Распределение клиентов по категориям
    returned = set(start_period & end_period)
    churned = set(start_period - end_period)
    new = set(end_period - start_period)

    if id_customer in returned:
        return 'returned'
    elif id_customer in churned:
        return 'churned'
    elif id_customer in new:
        return 'new'
    else:
        return None  # или 'other'
    

def determine_retention(start_period, end_period):
    '''
    Определяет процент вернувшихся клиентов
 
    Parameters
    ----------
    start_period - массив клиентов которые делали заказ в начале периода
    end_period - массив клиентов которые делали заказ в конце периода

    Returns
    -------
    retention

    '''   
    # Определение постоянных клиентов
    churned = set(start_period - end_period)
    retention = (len(end_period) - len(churned))/len(start_period) * 100
    # print(f"Процент вернувщихся клиентов:{retention}%. За период {start_period} - {end_period}")
    return retention
