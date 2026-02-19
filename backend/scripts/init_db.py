import os
import pymysql
from pathlib import Path
from dotenv import load_dotenv

env_path = Path(__file__).resolve().parents[2] / ".env"
load_dotenv(env_path)
password = os.getenv("MYSQL_PASSWORD", "")
user = os.getenv("MYSQL_USER", "root")
host = os.getenv("MYSQL_HOST", "localhost")
db = os.getenv("MYSQL_DB", "skillswap")

conn = pymysql.connect(host=host, user=user, password=password)
cur = conn.cursor()
cur.execute(f"CREATE DATABASE IF NOT EXISTS {db} CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;")
conn.commit()
cur.close()
conn.close()
print("Database ensured:", db)
