--Для хранения информации, создадим BD cosmetics_shop и заполним ее таблицами


--Создаем таблицу shop_customer
create table shop_customer (
    id_customer int primary key ,
    email varchar(100),
    age_customer numeric,
    gender varchar(100),
    address varchar(100),
    city varchar(100),
    region varchar(100),
    )

    
ADD colu
    
--Создаем таблицу shop_order
create table shop_order (
	id_order int primary key,
	created_order date,
	id_customer int, 
	foreign key(id_customer) references shop_customer(id_customer))
	
--Создаем таблицу shop_orderitem
create table shop_orderitem (
	id Serial primary key,
	id_order int,
	id_product int,
	quantity int,
	foreign key (id_order) references shop_order(id_order)
	)

alter table shop_orderitem
add constraint id_product
foreign key (id_product)
references shop_product(id_product);	
	

create table shop_product (
	id_product	int primary key,
	title_product	varchar(100),
	id_category	int,
	price int,
	foreign key (id_category) references shop_productcategory(id_category))
	
create table shop_productcategory (
	title_category	varchar(100),
	id_category	int primary key)


	

	



