import os 
import mysql.connector
from mysql.connector import pooling
print("Value: ",os.getenv("MYSQL_HOST"),os.getenv("MYSQL_PASSWORD", ""))
DB_CONFIG = {
    "host":os.getenv("MYSQL_HOST", "127.0.0.1"), # 127.0.0.1
    "user":os.getenv("MYSQL_USER", "root"),
    "password":os.getenv("MYSQL_PASSWORD", ""),
    "database":os.getenv("MYSQL_DB", "dipen"),
}

pool = pooling.MySQLConnectionPool(pool_name="mypool", pool_size=5, **DB_CONFIG)

def get_conn():
    return pool.get_connection()