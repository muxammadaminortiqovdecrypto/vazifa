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
def create_table():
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


def insert_user_info(tg_id, full_name, username):
    conn = get_connect()
    cursor = conn.cursor()

    try:

        cursor.execute('''INSERT INTO users_info (tg_id, full_name, username) VALUES (%s, %s, %s) ON CONFLICT (tg_id) DO NOTHING''',
                   (tg_id, full_name, username))
    except Exception as e:
        print(f"Error occurred while inserting user info: {e}")
    finally:
        conn.commit()
        cursor.close()
        conn.close()
