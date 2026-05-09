from database.connection import get_connection


def init_db():
    with get_connection() as connection:
        cursor = connection.cursor()
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                price REAL NOT NULL,
                quantity INTEGER NOT NULL
            )
            """
        )

        cursor.execute("SELECT COUNT(*) FROM products")
        products_count = cursor.fetchone()[0]

        if products_count == 0:
            cursor.executemany(
                "INSERT INTO products (name, price, quantity) VALUES (?, ?, ?)",
                [
                    ("Notebook", 120.0, 14),
                    ("Keyboard", 45.5, 9),
                    ("Mouse", 25.0, 18),
                ],
            )

        connection.commit()
