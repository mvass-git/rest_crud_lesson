from flask import Flask, redirect, render_template, request, url_for

from database.init_db import init_db
from database.queries import get_all_products, create_product, delete_product


app = Flask(__name__)


@app.route("/")
def index():
    products = get_all_products()
    return render_template("index.html", products=products)

@app.route("/create", methods=["POST"])
def create():
    create_product(request.form.get("name"), request.form.get("price"), request.form.get("quantity"))
    return redirect(url_for("index"))

@app.route("/products/<int:product_id>/delete", methods=["POST"])
def delete(product_id):
    delete_product(product_id) 
    return redirect(url_for("index"))

# TODO:
# 1. Імпортувати функції для create, update, delete з database/queries.py
# 2. Додати маршрут для створення товару:
#    /products/create
# 3. Додати маршрут для оновлення товару:
#    /products/<int:product_id>/update
# 4. Додати маршрут для видалення товару:
#    /products/<int:product_id>/delete
# 5. Усередині маршрутів отримати дані з request.form
# 6. Після виконання запиту робити redirect(url_for("index"))


init_db()


if __name__ == "__main__":
    app.run(debug=True)
