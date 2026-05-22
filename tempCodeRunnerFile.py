import psycopg2

from load import *

def get_connect():
    return psycopg2.connect(
        database=DB_name,
        user=DB_user,
        password=DB_password,
        host=DB_host,
        port=DB_port
                    )

conn=get_connect()
cursor=conn.cursor()


cursor.execute('''CREATE TABLE IF NOT EXISTS users_info(
    id SERIAL PRIMARY KEY,
    tg_id BIGINT UNIQUE NOT NULL,
    full_name VARCHAR(255), 
    username VARCHAR(255)
)''')

conn.commit()
cursor.close()
conn.close()
