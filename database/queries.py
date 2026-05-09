# TODO:
# 1. Додайте декоратор @with_connection до кожної функції.
# 2. Першими параметрами функцій мають бути connection, cursor.
# 3. Реалізуйте SQL-запити для CRUD-операцій.


def get_all_products():
    # TODO: Виконати SELECT-запит, щоб отримати всі товари.
    # Підказка:
    # cursor.execute("SELECT * FROM products ORDER BY id DESC")
    # return cursor.fetchall()
    return []


def create_product(name, price, quantity):
    # TODO: Додати новий товар у таблицю products.
    # Після INSERT не забудьте зберегти зміни через connection.commit().
    return None


def update_product(product_id, name, price, quantity):
    # TODO: Оновити товар за його id.
    # Підказка: використайте UPDATE products ... WHERE id = ?
    return None


def delete_product(product_id):
    # TODO: Видалити товар за його id.
    # Після DELETE не забудьте connection.commit().
    return None
