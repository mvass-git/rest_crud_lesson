from functools import wraps
import sqlite3
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "products.db"


def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


# TODO:
# Напишіть декоратор with_connection.
# Він має:
# 1. Приймати функцію func
# 2. Створювати wrapper за допомогою @wraps(func)
# 3. Відкривати з'єднання через with get_connection() as connection
# 4. Створювати cursor
# 5. Викликати func(connection, cursor, *args, **kwargs)
#
# Заготовка:
#
# def with_connection(func):
#     @wraps(func)
#     def wrapper(*args, **kwargs):
#         ...
#
#     return wrapper

def with_connection(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        with get_connection() as conn:
            return func(conn, conn.cursor(), *args)
    return wrapper

