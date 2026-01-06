import os
from dotenv import load_dotenv

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
load_dotenv(os.path.join(BASE_DIR, "app.env"))

DB_USER = "root"
DB_PASSWORD = "12345"
DB_HOST = "localhost"
DB_NAME = "book_api_db"

DATABASE_URL = f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:3306/{DB_NAME}"

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = "HS256"
print("DB_HOST =", DB_HOST)
print("DB_USER =", DB_USER)
