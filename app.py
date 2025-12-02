from flask import Flask,render_template, redirect,url_for,abort
from sqlalchemy import select,func
from models import Product, Category, Customer, Order
from pathlib import Path
from datetime import datetime
from db import db

app = Flask(__name__)
# make flask use squlite database with filename provide
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
# this make sure data live in the same current dir as app
app.instance_path = Path(".").resolve()
db.init_app(app)

@app.route("/")
def home():
    return render_template("home.html",my_list=["Thuc","Lisa"])

@app.route("/categories")
def categories():
    categories = db.session.execute(select(Category)).scalars().all()
    return render_template("categories.html",categories=categories)
@app.route("/categories/<string:name>")
def cat_by_id(name):
    statement1= select(Category).where(Category.name == name)
    category = db.session.execute(statement1).scalar()
    return render_template("categories_details.html", category=category)


@app.route("/customers")
def customers():
    customers = db.session.execute(select(Customer)).scalars().all()
    return render_template("customers.html",customers=customers)
@app.route("/customers/<int:id>")
def customers_display(id):
    statement1= select(Customer).where(Customer.id == id)
    customer = db.session.execute(statement1).scalar()
    return render_template("customer_detail.html",customer=customer)

@app.route("/products")
def product():
    products = db.session.execute(select(Product)).scalars().all()
    return render_template("products.html", products=products)
@app.route("/categories/<string:name>/products")
def product_by_name(name):
    statement= select(Product).where(Product.category.has(Category.name == name))
    products = db.session.execute(statement).scalars().all()
    return render_template("products.html",products=products)

@app.route("/orders")
def orders():
    orders = db.session.execute(select(Order)).scalars().all()
    return render_template('orders.html',orders = orders)
@app.route("/orders/<int:id>")
def order_by_id(id):
    order = db.session.execute(select(Order).where(Order.id == id)).scalar_one_or_none()
    if order is None:
        abort(404)
    return render_template('order.html',order=order)
@app.route("/orders/<int:id>/complete", methods=["POST"])
def complete_order(id):
    stmt = select(Order).where(Order.id == id)
    order = db.session.execute(stmt).scalar_one_or_none()

    if order is None:
        abort(404)
    try:
        order.complete()

        db.session.add(order)
        db.session.commit()
    except ValueError as e:
        # Inventory failure → Show error page, status 409 Conflict
        return render_template("error.html", message=str(e)), 409

    return redirect(url_for("order_by_id", id=id))


if __name__ == "__main__":
    app.run(debug=True,port=8888)

