import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'auramarine_ultra_secure_token_99x'
    MYSQL_HOST = 'localhost'
    MYSQL_USER = 'root'
    MYSQL_PASSWORD = '123456'  # Change this to your exact MySQL Password
    MYSQL_DB = 'auramarine_db'
    MYSQL_CURSORCLASS = 'DictCursor'