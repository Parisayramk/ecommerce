import os
from dotenv import load_dotenv
import pymysql

load_dotenv()
HOST = os.getenv('DB_HOST', '127.0.0.1')
PORT = int(os.getenv('DB_PORT', 3306))
USER = os.getenv('DB_USER')
PASSWORD = os.getenv('DB_PASSWORD')

try:
    conn = pymysql.connect(host=HOST, user=USER, password=PASSWORD, port=PORT)
    with conn.cursor() as cur:
        cur.execute("CREATE DATABASE IF NOT EXISTS midlevel_ecommerce CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;")
    conn.commit()
    conn.close()
    print('Database ensured: midlevel_ecommerce')
except Exception as e:
    print('Failed creating database:', e)
