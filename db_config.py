import mysql.connector

def make_connect():   

    conn = mysql.connector.connect(
        host='localhost',
        user='root',
        password='actowiz',
        database='toters'
    )
    return conn

def create(table_name: str):
    query = f"""
    CREATE TABLE IF NOT EXISTS {table_name} (

    product_id BIGINT PRIMARY KEY,
    product_name VARCHAR(255),
    product_description TEXT,
    category_id INT,
    diet_info JSON,
    
    product_IMG JSON,
    
    measurement_unit VARCHAR(10),
    measurement_value INT,
    
    price BIGINT,
    price_usd DECIMAL(10,2),
    
    store_item_id BIGINT,
    store_id INT,
    
    stock_level INT,
    is_available BOOLEAN,
    
    currency VARCHAR(10)

);    

    """
    conn = make_connect()
    cursor = conn.cursor()
    cursor.execute(query)
    conn.commit()
    conn.close()
    
def insert_into_db(table_name: str, data: dict):
    cols = ",".join(list(data.keys()))
    vals = "".join([len(data.keys()) * '%s,']).strip(',')
    q = f"""INSERT INTO {table_name} ({cols}) VALUES ({vals})"""
    conn = make_connect()
    cursor = conn.cursor()
    cursor.execute(q, tuple(data.values()))
    conn.commit()
    
