# TODO:
# 1. Додайте декоратор @with_connection до кожної функції.
# 2. Першими параметрами функцій мають бути connection, cursor.
# 3. Реалізуйте SQL-запити для CRUD-операцій.
from database.connection import with_connection

@with_connection
def get_all_products(connection, cursor):
    # TODO: Виконати SELECT-запит, щоб отримати всі товари.
    # Підказка:
    # cursor.execute("SELECT * FROM products ORDER BY id DESC")
    # return cursor.fetchall()
    q = """
    SELECT * FROM products
    """
    cursor.execute(q)
    return cursor.fetchall()

@with_connection
def create_product(connection, cursor, name, price, quantity):
    # TODO: Додати новий товар у таблицю products.
    # Після INSERT не забудьте зберегти зміни через connection.commit().
    q = """
    INSERT INTO products (name, price, quantity) VALUES (?, ?, ?)
    """
    cursor.execute(q, (name, price, quantity))

    connection.commit()

    return None


def update_product(product_id, name, price, quantity):
    # TODO: Оновити товар за його id.
    # Підказка: використайте UPDATE products ... WHERE id = ?
    return None

@with_connection
def delete_product(connection, cursor, product_id):
    # TODO: Видалити товар за його id.
    # Після DELETE не забудьте connection.commit().
    q = """
    DELETE FROM products WHERE id = ?
    """
    cursor.execute(q, (product_id,))
    return None
