import os
from dotenv import load_dotenv
from neo4j import GraphDatabase
from prettytable import PrettyTable

# Загрузка переменных окружения
load_dotenv()

# Получение учетных данных Neo4j из переменных окружения
NEO4J_URI = os.getenv("NEO4J_URI", "bolt://localhost:7687")
NEO4J_USERNAME = os.getenv("NEO4J_USERNAME", "neo4j")
NEO4J_PASSWORD = os.getenv("NEO4J_PASSWORD", "password")
NEO4J_DBNAME = os.getenv("NEO4J_DBNAME", "neo4j") 


def clear_db(session):
    """Функция для очистки базы данных"""
    session.run("MATCH (n) DETACH DELETE n")


def create_photocenter_db(session):
    # Создание поставщиков
    suppliers_query = """
    CREATE (p1:Поставщик {
        supplierID: 1,
        supplierName: 'Поставщик 1',
        type: 'Оборудование',
        specialization: 'Поставка фотооборудования и техники'
    })
    CREATE (p2:Поставщик {
        supplierID: 2,
        supplierName: 'Поставщик 2',
        type: 'Товары',
        specialization: 'Фототовары и принадлежности'
    })
    CREATE (p3:Поставщик {
        supplierID: 3,
        supplierName: 'Поставщик 3',
        type: 'Бумага',
        specialization: 'Расходные материалы и фотобумага'
    })
    """
    session.run(suppliers_query)
    
    # Создание офиса
    office_query = """
    CREATE (o:Офис {
        officeID: 1,
        officeName: 'Офис 1'
    })
    """
    session.run(office_query)
    
    # Создание филиалов
    branches_query = """
    CREATE (f1:Филиал {
        branchID: 1,
        branchName: 'Филиал 1',
        photo_paper_quantity: 500,
        photo_albums_quantity: 50,
        photo_cameras_quantity: 10,
        editing_software_licenses: 5
    })
    CREATE (f2:Филиал {
        branchID: 2,
        branchName: 'Филиал 2',
        photo_paper_quantity: 300,
        photo_albums_quantity: 30,
        photo_cameras_quantity: 5,
        editing_software_licenses: 3
    })
    CREATE (f3:Филиал {
        branchID: 3,
        branchName: 'Филиал 3',
        photo_paper_quantity: 400,
        photo_albums_quantity: 40,
        photo_cameras_quantity: 8,
        editing_software_licenses: 4
    })
    CREATE (f4:Филиал {
        branchID: 4,
        branchName: 'Филиал 4',
        photo_paper_quantity: 250,
        photo_albums_quantity: 25,
        photo_cameras_quantity: 4,
        editing_software_licenses: 2
    })
    CREATE (f5:Филиал {
        branchID: 5,
        branchName: 'Филиал 5',
        photo_paper_quantity: 350,
        photo_albums_quantity: 35,
        photo_cameras_quantity: 6,
        editing_software_licenses: 3
    })
    CREATE (f6:Филиал {
        branchID: 6,
        branchName: 'Филиал 6',
        photo_paper_quantity: 600,
        photo_albums_quantity: 60,
        photo_cameras_quantity: 12,
        editing_software_licenses: 6
    })
    CREATE (f7:Филиал {
        branchID: 7,
        branchName: 'Филиал 7',
        photo_paper_quantity: 200,
        photo_albums_quantity: 20,
        photo_cameras_quantity: 3,
        editing_software_licenses: 2
    })
    """
    session.run(branches_query)
    
    # Создание киосков
    kiosks_query = """
    CREATE (k1:Киоск {
        kioskID: 1,
        kioskName: 'Киоск 1',
        photo_paper_quantity: 100,
        photo_albums_quantity: 15,
        photo_cameras_quantity: 2,
        order_forms_quantity: 200
    })
    CREATE (k2:Киоск {
        kioskID: 2,
        kioskName: 'Киоск 2',
        photo_paper_quantity: 80,
        photo_albums_quantity: 10,
        photo_cameras_quantity: 1,
        order_forms_quantity: 150
    })
    CREATE (k3:Киоск {
        kioskID: 3,
        kioskName: 'Киоск 3',
        photo_paper_quantity: 120,
        photo_albums_quantity: 18,
        photo_cameras_quantity: 2,
        order_forms_quantity: 250
    })
    CREATE (k4:Киоск {
        kioskID: 4,
        kioskName: 'Киоск 4',
        photo_paper_quantity: 60,
        photo_albums_quantity: 8,
        photo_cameras_quantity: 1,
        order_forms_quantity: 100
    })
    CREATE (k5:Киоск {
        kioskID: 5,
        kioskName: 'Киоск 5',
        photo_paper_quantity: 90,
        photo_albums_quantity: 12,
        photo_cameras_quantity: 1,
        order_forms_quantity: 180
    })
    CREATE (k6:Киоск {
        kioskID: 6,
        kioskName: 'Киоск 6',
        photo_paper_quantity: 150,
        photo_albums_quantity: 20,
        photo_cameras_quantity: 3,
        order_forms_quantity: 300
    })
    CREATE (k7:Киоск {
        kioskID: 7,
        kioskName: 'Киоск 7',
        photo_paper_quantity: 70,
        photo_albums_quantity: 9,
        photo_cameras_quantity: 1,
        order_forms_quantity: 120
    })
    """
    session.run(kiosks_query)
    
    # Создание клиентов
    clients_query = """
    CREATE (c1:Клиент {
        clientID: 1,
        clientName: 'Клиент 1',
        type: 'Профессионал',
        discount_card: true
    })
    CREATE (c2:Клиент {
        clientID: 2,
        clientName: 'Клиент 2',
        type: 'Любитель',
        discount_card: false
    })
    CREATE (c3:Клиент {
        clientID: 3,
        clientName: 'Клиент 3',
        type: 'Профессионал',
        discount_card: true
    })
    CREATE (c4:Клиент {
        clientID: 4,
        clientName: 'Клиент 4',
        type: 'Любитель',
        discount_card: true
    })
    CREATE (c5:Клиент {
        clientID: 5,
        clientName: 'Клиент 5',
        type: 'Профессионал',
        discount_card: true
    })
    CREATE (c6:Клиент {
        clientID: 6,
        clientName: 'Клиент 6',
        type: 'Любитель',
        discount_card: false
    })
    CREATE (c7:Клиент {
        clientID: 7,
        clientName: 'Клиент 7',
        type: 'Профессионал',
        discount_card: true
    })
    """
    session.run(clients_query)
    
    # Создание связей управления - офис управляет филиалами
    office_branch_relations = """
    MATCH (o:Офис {officeID: 1})
    MATCH (f1:Филиал {branchID: 1})
    MATCH (f2:Филиал {branchID: 2})
    MATCH (f3:Филиал {branchID: 3})
    MATCH (f4:Филиал {branchID: 4})
    MATCH (f5:Филиал {branchID: 5})
    MATCH (f6:Филиал {branchID: 6})
    MATCH (f7:Филиал {branchID: 7})
    CREATE (o)-[:УПРАВЛЯЕТ]->(f1)
    CREATE (o)-[:УПРАВЛЯЕТ]->(f2)
    CREATE (o)-[:УПРАВЛЯЕТ]->(f3)
    CREATE (o)-[:УПРАВЛЯЕТ]->(f4)
    CREATE (o)-[:УПРАВЛЯЕТ]->(f5)
    CREATE (o)-[:УПРАВЛЯЕТ]->(f6)
    CREATE (o)-[:УПРАВЛЯЕТ]->(f7)
    """
    session.run(office_branch_relations)
    
    # Создание связей управления - филиалы управляют киосками
    branch_kiosk_relations = """
    MATCH (f1:Филиал {branchID: 1})
    MATCH (f2:Филиал {branchID: 2})
    MATCH (f3:Филиал {branchID: 3})
    MATCH (f4:Филиал {branchID: 4})
    MATCH (f5:Филиал {branchID: 5})
    MATCH (f6:Филиал {branchID: 6})
    MATCH (f7:Филиал {branchID: 7})
    MATCH (k1:Киоск {kioskID: 1})
    MATCH (k2:Киоск {kioskID: 2})
    MATCH (k3:Киоск {kioskID: 3})
    MATCH (k4:Киоск {kioskID: 4})
    MATCH (k5:Киоск {kioskID: 5})
    MATCH (k6:Киоск {kioskID: 6})
    MATCH (k7:Киоск {kioskID: 7})
    CREATE (f1)-[:УПРАВЛЯЕТ]->(k1)
    CREATE (f2)-[:УПРАВЛЯЕТ]->(k2)
    CREATE (f3)-[:УПРАВЛЯЕТ]->(k3)
    CREATE (f4)-[:УПРАВЛЯЕТ]->(k4)
    CREATE (f5)-[:УПРАВЛЯЕТ]->(k5)
    CREATE (f6)-[:УПРАВЛЯЕТ]->(k6)
    CREATE (f7)-[:УПРАВЛЯЕТ]->(k7)
    """
    session.run(branch_kiosk_relations)
    
    # Создание связей клиентов - предпочтения филиалов
    client_branch_relations = """
    MATCH (c1:Клиент {clientID: 1})
    MATCH (c2:Клиент {clientID: 2})
    MATCH (c3:Клиент {clientID: 3})
    MATCH (c4:Клиент {clientID: 4})
    MATCH (c5:Клиент {clientID: 5})
    MATCH (c6:Клиент {clientID: 6})
    MATCH (c7:Клиент {clientID: 7})
    MATCH (f1:Филиал {branchID: 1})
    MATCH (f2:Филиал {branchID: 2})
    MATCH (f3:Филиал {branchID: 3})
    MATCH (f4:Филиал {branchID: 4})
    MATCH (f5:Филиал {branchID: 5})
    MATCH (f6:Филиал {branchID: 6})
    MATCH (f7:Филиал {branchID: 7})
    CREATE (c1)-[:ПРЕДПОЧИТАЕТ]->(f1)
    CREATE (c2)-[:ПРЕДПОЧИТАЕТ]->(f2)
    CREATE (c3)-[:ПРЕДПОЧИТАЕТ]->(f3)
    CREATE (c4)-[:ПРЕДПОЧИТАЕТ]->(f4)
    CREATE (c5)-[:ПРЕДПОЧИТАЕТ]->(f5)
    CREATE (c6)-[:ПРЕДПОЧИТАЕТ]->(f6)
    CREATE (c7)-[:ПРЕДПОЧИТАЕТ]->(f7)
    """
    session.run(client_branch_relations)
    
    # Создание связей клиентов - использование киосков
    client_kiosk_relations = """
    MATCH (c1:Клиент {clientID: 1})
    MATCH (c2:Клиент {clientID: 2})
    MATCH (c3:Клиент {clientID: 3})
    MATCH (c4:Клиент {clientID: 4})
    MATCH (c5:Клиент {clientID: 5})
    MATCH (c6:Клиент {clientID: 6})
    MATCH (c7:Клиент {clientID: 7})
    MATCH (k1:Киоск {kioskID: 1})
    MATCH (k2:Киоск {kioskID: 2})
    MATCH (k3:Киоск {kioskID: 3})
    MATCH (k4:Киоск {kioskID: 4})
    MATCH (k5:Киоск {kioskID: 5})
    MATCH (k6:Киоск {kioskID: 6})
    MATCH (k7:Киоск {kioskID: 7})
    CREATE (c1)-[:ПОЛЬЗУЕТСЯ]->(k1)
    CREATE (c2)-[:ПОЛЬЗУЕТСЯ]->(k2)
    CREATE (c3)-[:ПОЛЬЗУЕТСЯ]->(k3)
    CREATE (c4)-[:ПОЛЬЗУЕТСЯ]->(k4)
    CREATE (c5)-[:ПОЛЬЗУЕТСЯ]->(k5)
    CREATE (c6)-[:ПОЛЬЗУЕТСЯ]->(k6)
    CREATE (c7)-[:ПОЛЬЗУЕТСЯ]->(k7)
    """
    session.run(client_kiosk_relations)
    
    # Создание связей поставок - поставщики поставляют в офис
    supplier_office_relations = """
    MATCH (p1:Поставщик {supplierID: 1})
    MATCH (p2:Поставщик {supplierID: 2})
    MATCH (p3:Поставщик {supplierID: 3})
    MATCH (o:Офис {officeID: 1})
    CREATE (p1)-[:ПОСТАВЛЯЕТ]->(o)
    CREATE (p2)-[:ПОСТАВЛЯЕТ]->(o)
    CREATE (p3)-[:ПОСТАВЛЯЕТ]->(o)
    """
    session.run(supplier_office_relations)
    
    # Создание связей поставок - офис распределяет по филиалам
    office_distribution_relations = """
    MATCH (o:Офис {officeID: 1})
    MATCH (f1:Филиал {branchID: 1})
    MATCH (f2:Филиал {branchID: 2})
    MATCH (f3:Филиал {branchID: 3})
    MATCH (f4:Филиал {branchID: 4})
    MATCH (f5:Филиал {branchID: 5})
    MATCH (f6:Филиал {branchID: 6})
    MATCH (f7:Филиал {branchID: 7})
    CREATE (o)-[:РАСПРЕДЕЛЯЕТ]->(f1)
    CREATE (o)-[:РАСПРЕДЕЛЯЕТ]->(f2)
    CREATE (o)-[:РАСПРЕДЕЛЯЕТ]->(f3)
    CREATE (o)-[:РАСПРЕДЕЛЯЕТ]->(f4)
    CREATE (o)-[:РАСПРЕДЕЛЯЕТ]->(f5)
    CREATE (o)-[:РАСПРЕДЕЛЯЕТ]->(f6)
    CREATE (o)-[:РАСПРЕДЕЛЯЕТ]->(f7)
    """
    session.run(office_distribution_relations)
    
    # Создание связей заказов клиентов
    client_orders_relations = """
    MATCH (c1:Клиент {clientID: 1}), (f1:Филиал {branchID: 1})
    CREATE (c1)-[:ЗАКАЗЫВАЕТ {order_type: 'Печать фотографий', quantity: 50, format: '10x15', paper_type: 'Глянцевая', urgency: 'Обычный', total_price: 1500, order_date: '2024-01-15'}]->(f1)
    """
    session.run(client_orders_relations)
    
    client_orders_relations2 = """
    MATCH (c2:Клиент {clientID: 2}), (k2:Киоск {kioskID: 2})
    CREATE (c2)-[:ЗАКАЗЫВАЕТ {order_type: 'Фотоальбом', quantity: 1, format: 'А4', paper_type: 'Стандартная', urgency: 'Обычный', total_price: 800, order_date: '2024-01-16'}]->(k2)
    """
    session.run(client_orders_relations2)
    
    client_orders_relations3 = """
    MATCH (c3:Клиент {clientID: 3}), (f3:Филиал {branchID: 3})
    CREATE (c3)-[:ЗАКАЗЫВАЕТ {order_type: 'Редактирование фото', quantity: 20, format: '15x21', paper_type: 'Матовая', urgency: 'Срочный', total_price: 2400, order_date: '2024-01-17'}]->(f3)
    """
    session.run(client_orders_relations3)
    
    client_orders_relations4 = """
    MATCH (c4:Клиент {clientID: 4}), (k4:Киоск {kioskID: 4})
    CREATE (c4)-[:ЗАКАЗЫВАЕТ {order_type: 'Фото на документы', quantity: 4, format: '3x4', paper_type: 'Стандартная', urgency: 'Обычный', total_price: 200, order_date: '2024-01-18'}]->(k4)
    """
    session.run(client_orders_relations4)
    
    client_orders_relations5 = """
    MATCH (c5:Клиент {clientID: 5}), (f5:Филиал {branchID: 5})
    CREATE (c5)-[:ЗАКАЗЫВАЕТ {order_type: 'Печать фотографий', quantity: 100, format: '20x30', paper_type: 'Глянцевая', urgency: 'Обычный', total_price: 5000, order_date: '2024-01-19'}]->(f5)
    """
    session.run(client_orders_relations5)
    
    client_orders_relations6 = """
    MATCH (c6:Клиент {clientID: 6}), (k6:Киоск {kioskID: 6})
    CREATE (c6)-[:ЗАКАЗЫВАЕТ {order_type: 'Фотоаппарат', quantity: 1, format: 'Цифровой', paper_type: 'Не применимо', urgency: 'Обычный', total_price: 25000, order_date: '2024-01-20'}]->(k6)
    """
    session.run(client_orders_relations6)
    
    client_orders_relations7 = """
    MATCH (c7:Клиент {clientID: 7}), (f7:Филиал {branchID: 7})
    CREATE (c7)-[:ЗАКАЗЫВАЕТ {order_type: 'Художественное фото', quantity: 10, format: '30x40', paper_type: 'Художественная', urgency: 'Срочный', total_price: 8000, order_date: '2024-01-21'}]->(f7)
    """
    session.run(client_orders_relations7)
    
    # Создание связей передачи заказов от киосков к филиалам
    kiosk_transfer_relations = """
    MATCH (k2:Киоск {kioskID: 2}), (f2:Филиал {branchID: 2})
    CREATE (k2)-[:ПЕРЕДАЕТ_ЗАКАЗ {order_type: 'Фотоальбом', quantity: 1, format: 'А4', paper_type: 'Стандартная', urgency: 'Обычный', total_price: 800, order_date: '2024-01-16', transfer_date: '2024-01-16'}]->(f2)
    """
    session.run(kiosk_transfer_relations)
    
    kiosk_transfer_relations2 = """
    MATCH (k4:Киоск {kioskID: 4}), (f4:Филиал {branchID: 4})
    CREATE (k4)-[:ПЕРЕДАЕТ_ЗАКАЗ {order_type: 'Фото на документы', quantity: 4, format: '3x4', paper_type: 'Стандартная', urgency: 'Обычный', total_price: 200, order_date: '2024-01-18', transfer_date: '2024-01-18'}]->(f4)
    """
    session.run(kiosk_transfer_relations2)
    
    kiosk_transfer_relations3 = """
    MATCH (k6:Киоск {kioskID: 6}), (f6:Филиал {branchID: 6})
    CREATE (k6)-[:ПЕРЕДАЕТ_ЗАКАЗ {order_type: 'Фотоаппарат', quantity: 1, format: 'Цифровой', paper_type: 'Не применимо', urgency: 'Обычный', total_price: 25000, order_date: '2024-01-20', transfer_date: '2024-01-20'}]->(f6)
    """
    session.run(kiosk_transfer_relations3)
    
    # Создание связей возврата заказов от филиалов к киоскам
    branch_return_relations = """
    MATCH (f2:Филиал {branchID: 2}), (k2:Киоск {kioskID: 2})
    CREATE (f2)-[:ВОЗВРАЩАЕТ_ЗАКАЗ {order_type: 'Фотоальбом', quantity: 1, format: 'А4', paper_type: 'Стандартная', urgency: 'Обычный', total_price: 800, order_date: '2024-01-16', return_date: '2024-01-17'}]->(k2)
    """
    session.run(branch_return_relations)
    
    branch_return_relations2 = """
    MATCH (f4:Филиал {branchID: 4}), (k4:Киоск {kioskID: 4})
    CREATE (f4)-[:ВОЗВРАЩАЕТ_ЗАКАЗ {order_type: 'Фото на документы', quantity: 4, format: '3x4', paper_type: 'Стандартная', urgency: 'Обычный', total_price: 200, order_date: '2024-01-18', return_date: '2024-01-19'}]->(k4)
    """
    session.run(branch_return_relations2)
    
    branch_return_relations3 = """
    MATCH (f6:Филиал {branchID: 6}), (k6:Киоск {kioskID: 6})
    CREATE (f6)-[:ВОЗВРАЩАЕТ_ЗАКАЗ {order_type: 'Фотоаппарат', quantity: 1, format: 'Цифровой', paper_type: 'Не применимо', urgency: 'Обычный', total_price: 25000, order_date: '2024-01-20', return_date: '2024-01-21'}]->(k6)
    """
    session.run(branch_return_relations3)
    
    # Создание связей покупки товаров клиентами
    client_purchase_relations = """
    MATCH (c1:Клиент {clientID: 1}), (f1:Филиал {branchID: 1})
    CREATE (c1)-[:ПОКУПАЕТ_ТОВАР {product_type: 'Фотобумага', quantity: 2, format: 'А4', total_price: 300, purchase_date: '2024-01-15'}]->(f1)
    """
    session.run(client_purchase_relations)
    
    client_purchase_relations2 = """
    MATCH (c2:Клиент {clientID: 2}), (k2:Киоск {kioskID: 2})
    CREATE (c2)-[:ПОКУПАЕТ_ТОВАР {product_type: 'Фотоальбом', quantity: 1, format: 'А4', total_price: 800, purchase_date: '2024-01-16'}]->(k2)
    """
    session.run(client_purchase_relations2)
    
    client_purchase_relations3 = """
    MATCH (c3:Клиент {clientID: 3}), (f3:Филиал {branchID: 3})
    CREATE (c3)-[:ПОКУПАЕТ_ТОВАР {product_type: 'Фотобумага', quantity: 5, format: '15x21', total_price: 750, purchase_date: '2024-01-17'}]->(f3)
    """
    session.run(client_purchase_relations3)
    
    client_purchase_relations4 = """
    MATCH (c4:Клиент {clientID: 4}), (k4:Киоск {kioskID: 4})
    CREATE (c4)-[:ПОКУПАЕТ_ТОВАР {product_type: 'Фотоаппарат', quantity: 1, format: 'Цифровой', total_price: 25000, purchase_date: '2024-01-18'}]->(k4)
    """
    session.run(client_purchase_relations4)
    
    client_purchase_relations5 = """
    MATCH (c5:Клиент {clientID: 5}), (f5:Филиал {branchID: 5})
    CREATE (c5)-[:ПОКУПАЕТ_ТОВАР {product_type: 'Фотобумага', quantity: 10, format: '20x30', total_price: 2000, purchase_date: '2024-01-19'}]->(f5)
    """
    session.run(client_purchase_relations5)
    
    client_purchase_relations6 = """
    MATCH (c6:Клиент {clientID: 6}), (f6:Филиал {branchID: 6})
    CREATE (c6)-[:ПОКУПАЕТ_ТОВАР {product_type: 'Фотоаппарат', quantity: 1, format: 'Цифровой', total_price: 25000, purchase_date: '2024-01-20'}]->(f6)
    """
    session.run(client_purchase_relations6)
    
    client_purchase_relations7 = """
    MATCH (c7:Клиент {clientID: 7}), (k7:Киоск {kioskID: 7})
    CREATE (c7)-[:ПОКУПАЕТ_ТОВАР {product_type: 'Фотобумага', quantity: 3, format: '30x40', total_price: 900, purchase_date: '2024-01-21'}]->(k7)
    """
    session.run(client_purchase_relations7)
    
    print("База данных фотоцентра создана успешно")



def query_1_client_types_statistics(session):
    # Статистика по типам клиентов
    query_types = """
    MATCH (c:Клиент)
    RETURN c.type AS Тип_клиента, count(c) AS Количество
    ORDER BY Количество DESC
    """
    types_result = session.run(query_types)
    
    print("Статистика по типам клиентов:")
    types_table = PrettyTable()
    types_table.field_names = ["Тип клиента", "Количество"]
    for result in types_result:
        types_table.add_row([
            result["Тип_клиента"],
            result["Количество"]
        ])
    print(types_table)
    
    # Статистика по дисконтным картам
    query_discount = """
    MATCH (c:Клиент)
    RETURN c.discount_card AS Есть_дисконтная_карта, count(c) AS Количество
    ORDER BY Количество DESC
    """
    discount_result = session.run(query_discount)
    
    print("\nСтатистика по дисконтным картам:")
    discount_table = PrettyTable()
    discount_table.field_names = ["Есть дисконтная карта", "Количество"]
    for result in discount_result:
        discount_status = "Да" if result["Есть_дисконтная_карта"] else "Нет"
        discount_table.add_row([
            discount_status,
            result["Количество"]
        ])
    print(discount_table)


def query_2_orders_by_urgency(session):
    query = """
    MATCH (c:Клиент)-[r:ЗАКАЗЫВАЕТ]->(n)
    RETURN 
        CASE 
            WHEN labels(n)[0] = 'Филиал' THEN n.branchName
            WHEN labels(n)[0] = 'Киоск' THEN n.kioskName
        END AS Название_точки,
        labels(n)[0] AS Тип_точки,
        count(CASE WHEN r.urgency = 'Срочный' THEN 1 END) AS Срочных_заказов,
        count(CASE WHEN r.urgency = 'Обычный' THEN 1 END) AS Обычных_заказов,
        sum(r.total_price) AS Общая_стоимость
    ORDER BY Срочных_заказов DESC
    """
    
    result = session.run(query)
    
    print("Анализ заказов по срочности:")
    table = PrettyTable()
    table.field_names = [
        "Название точки", "Тип точки", "Срочных заказов", 
        "Обычных заказов", "Общая стоимость"
    ]
    for row in result:
        table.add_row([
            row["Название_точки"],
            row["Тип_точки"],
            row["Срочных_заказов"],
            row["Обычных_заказов"],
            row["Общая_стоимость"] or 0
        ])
    print(table)


def query_3_top_expensive_orders(session):   
    query = """
    MATCH (c:Клиент)-[r:ЗАКАЗЫВАЕТ]->(n)
    RETURN c.clientName AS Клиент, 
           c.type AS Тип_клиента,
           r.order_type AS Тип_заказа,
           r.total_price AS Стоимость,
           r.order_date AS Дата_заказа
    ORDER BY r.total_price DESC
    LIMIT 5
    """
    
    result = session.run(query)
    
    print("Топ-5 самых дорогих заказов:")
    table = PrettyTable()
    table.field_names = [
        "Клиент", "Тип клиента", "Тип заказа", "Стоимость", "Дата заказа"
    ]
    for row in result:
        table.add_row([
            row["Клиент"],
            row["Тип_клиента"],
            row["Тип_заказа"],
            row["Стоимость"],
            row["Дата_заказа"]
        ])
    print(table)


def query_4_inventory_analysis(session): 
    query = """
    MATCH (f:Филиал)
    RETURN f.branchName AS Филиал,
           f.photo_paper_quantity AS Фотобумага,
           f.photo_albums_quantity AS Фотоальбомы,
           f.photo_cameras_quantity AS Фотоаппараты,
           f.editing_software_licenses AS Лицензии_ПО,
           (f.photo_paper_quantity + f.photo_albums_quantity + f.photo_cameras_quantity) AS Общий_остаток
    ORDER BY Общий_остаток DESC
    """
    
    result = session.run(query)
    
    print("Анализ остатков товаров в филиалах:")
    table = PrettyTable()
    table.field_names = [
        "Филиал", "Фотобумага", "Фотоальбомы", "Фотоаппараты", 
        "Лицензии ПО", "Общий остаток"
    ]
    for row in result:
        table.add_row([
            row["Филиал"],
            row["Фотобумага"],
            row["Фотоальбомы"],
            row["Фотоаппараты"],
            row["Лицензии_ПО"],
            row["Общий_остаток"]
        ])
    print(table)


def query_5_orders_via_kiosks_vs_direct(session):
    query = """
    MATCH (c:Клиент)-[r:ЗАКАЗЫВАЕТ]->(n)
    WITH labels(n)[0] AS Тип_точки, count(*) AS Количество_заказов, sum(r.total_price) AS Общая_стоимость
    RETURN 
        CASE 
            WHEN Тип_точки = 'Филиал' THEN 'Прямые заказы в филиалы'
            WHEN Тип_точки = 'Киоск' THEN 'Заказы через киоски'
        END AS Способ_заказа,
        Количество_заказов,
        Общая_стоимость,
        round(Общая_стоимость / Количество_заказов, 2) AS Средний_чек
    ORDER BY Количество_заказов DESC
    """
    
    result = session.run(query)
    
    print("Статистика заказов по способу оформления:")
    table = PrettyTable()
    table.field_names = [
        "Способ заказа", "Количество заказов", "Общая стоимость", "Средний чек"
    ]
    for row in result:
        table.add_row([
            row["Способ_заказа"],
            row["Количество_заказов"],
            row["Общая_стоимость"],
            row["Средний_чек"]
        ])
    print(table)


def query_6_all_orders_with_service_point_type(session):
    query = """
    MATCH (c:Клиент)-[r:ЗАКАЗЫВАЕТ]->(n)
    RETURN c.clientName AS Клиент,
           c.type AS Тип_клиента,
           labels(n)[0] AS Тип_точки,
           CASE 
               WHEN labels(n)[0] = 'Филиал' THEN n.branchName
               WHEN labels(n)[0] = 'Киоск' THEN n.kioskName
           END AS Название_точки,
           r.order_type AS Тип_заказа,
           r.quantity AS Количество,
           r.format AS Формат,
           r.total_price AS Стоимость
    ORDER BY c.clientName
    """
    
    result = session.run(query)
    
    print("Все заказы с указанием типа точки обслуживания:")
    table = PrettyTable()
    table.field_names = [
        "Клиент", "Тип клиента", "Тип точки", "Название точки",
        "Тип заказа", "Количество", "Формат", "Стоимость"
    ]
    for row in result:
        table.add_row([
            row["Клиент"],
            row["Тип_клиента"],
            row["Тип_точки"],
            row["Название_точки"],
            row["Тип_заказа"],
            row["Количество"],
            row["Формат"],
            row["Стоимость"]
        ])
    print(table)


def query_7_sales_analysis_by_points(session):
    query = """
    MATCH (c:Клиент)-[r:ПОКУПАЕТ_ТОВАР]->(n)
    RETURN 
        CASE 
            WHEN labels(n)[0] = 'Филиал' THEN n.branchName
            WHEN labels(n)[0] = 'Киоск' THEN n.kioskName
        END AS Название_точки,
        labels(n)[0] AS Тип_точки,
        r.product_type AS Тип_товара,
        count(*) AS Количество_покупок,
        sum(r.total_price) AS Общая_выручка,
        round(avg(r.total_price), 2) AS Средний_чек
    ORDER BY Общая_выручка DESC
    """
    
    result = session.run(query)
    
    print("Анализ продаж товаров по точкам:")
    table = PrettyTable()
    table.field_names = [
        "Название точки", "Тип точки", "Тип товара", "Количество покупок",
        "Общая выручка", "Средний чек"
    ]
    for row in result:
        table.add_row([
            row["Название_точки"],
            row["Тип_точки"],
            row["Тип_товара"],
            row["Количество_покупок"],
            row["Общая_выручка"],
            row["Средний_чек"]
        ])
    print(table)


def query_8_management_hierarchy(session): 
    query = """
    MATCH (o:Офис)-[:УПРАВЛЯЕТ]->(f:Филиал)-[:УПРАВЛЯЕТ]->(k:Киоск)
    RETURN o.officeName AS Офис,
           f.branchName AS Филиал,
           k.kioskName AS Киоск
    ORDER BY f.branchName, k.kioskName
    """
    
    result = session.run(query)
    
    print("Иерархия управления:")
    table = PrettyTable()
    table.field_names = ["Офис", "Филиал", "Киоск"]
    for row in result:
        table.add_row([
            row["Офис"],
            row["Филиал"],
            row["Киоск"]
        ])
    print(table)


def query_9_clients_and_preferences(session): 
    query = """
    MATCH (c:Клиент)-[:ПРЕДПОЧИТАЕТ]->(f:Филиал)
    MATCH (c)-[:ПОЛЬЗУЕТСЯ]->(k:Киоск)
    RETURN c.clientName AS Клиент,
           c.type AS Тип_клиента,
           c.discount_card AS Дисконтная_карта,
           f.branchName AS Предпочитаемый_филиал,
           k.kioskName AS Используемый_киоск
    ORDER BY c.clientName
    """
    
    result = session.run(query)
    
    print("Клиенты и их предпочтения:")
    table = PrettyTable()
    table.field_names = [
        "Клиент", "Тип клиента", "Дисконтная карта", 
        "Предпочитаемый филиал", "Используемый киоск"
    ]
    for row in result:
        discount_status = "Да" if row["Дисконтная_карта"] else "Нет"
        table.add_row([
            row["Клиент"],
            row["Тип_клиента"],
            discount_status,
            row["Предпочитаемый_филиал"],
            row["Используемый_киоск"]
        ])
    print(table)


def query_10_database_overview(session):
    query = """
    MATCH (n)
    RETURN labels(n)[0] AS Тип_узла,
           count(n) AS Количество
    ORDER BY Количество DESC
    """
    
    result = session.run(query)
    
    print("Общая статистика по всем типам узлов:")
    table = PrettyTable()
    table.field_names = ["Тип узла", "Количество"]
    for row in result:
        table.add_row([
            row["Тип_узла"],
            row["Количество"]
        ])
    print(table)


def run_all_10_queries(session):
    query_1_client_types_statistics(session)
    query_2_orders_by_urgency(session)
    query_3_top_expensive_orders(session)
    query_4_inventory_analysis(session)
    query_5_orders_via_kiosks_vs_direct(session)
    query_6_all_orders_with_service_point_type(session)
    query_7_sales_analysis_by_points(session)
    query_8_management_hierarchy(session)
    query_9_clients_and_preferences(session)
    query_10_database_overview(session)


def main():
    """Основная функция"""
    try:
        # Подключение к базе данных Neo4j
        with GraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USERNAME, NEO4J_PASSWORD)) as driver:
            with driver.session(database=NEO4J_DBNAME) as session:
                print("Подключение успешно установлено!")
                
                # Очистка базы данных
                clear_db(session)
                
                # Создание базы данных фотоцентра
                create_photocenter_db(session)
                                
                # Выполнение всех 10 запросов для анализа
                run_all_10_queries(session)
                
    except Exception as e:
        print(f"Произошла ошибка: {e}")


if __name__ == "__main__":
    main()
