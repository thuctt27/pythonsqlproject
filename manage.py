from db import db
from app import app 
from models import Category,Product, Customer, Order, ProductOrder
from sqlalchemy import select, func
import random
from datetime import datetime,timedelta 
import sys
import csv 
def create_table():
    with app.app_context():
        db.create_all()

def drop_table():
    with app.app_context():
        db.drop_all()

def generate_order(): 
    with app.app_context():
        random_customer = db.session.execute(select(Customer).order_by(func.random())).scalar()
        days = random.randint(1,30)
        random_date = datetime.now() - timedelta(days=random.randint(1, 3), hours=random.randint(0, 15), minutes=random.randint(0, 30))
        new_order = Order(customer= random_customer,created=random_date)
        db.session.add(new_order)

        num_product = random.randint(4,6)
        random_product = db.session.execute(select(Product).order_by(func.random()).limit(num_product)).scalars().all()
        for prod in random_product:
            item = ProductOrder(
                quantity = random.randint(1,5),
                product = prod,
                order = new_order
            )
            db.session.add(item)
        db.session.commit()


def import_table(csv_path="products.csv"):
    with app.app_context():
        with open(csv_path,newline='',encoding='utf-8') as f:
            reader = csv.DictReader(f)
            
            for row in reader:
                category = row['category']
                category_obj = Category.query.filter_by(name=category).first()

                if not category_obj:
                    category_obj = Category(name=category)
                    db.session.add(category_obj)

                prod = Product(
                    name = row['name'],
                    price = float(row['price']),
                    available = int(row['available']),
                    category=category_obj
                )
                db.session.add(prod)
        db.session.commit()

def import_customers(csv_path="customers.csv"):
    with app.app_context():
        with open(csv_path,newline='',encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                cus = Customer(
                    name = row['name'],
                    phone = row['phone']
                )
                db.session.add(cus)
            db.session.commit()

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print('please run script with either create,drop,or import')
    else:
        command = sys.argv[1].lower()
        if command == "create":
            create_table()
        elif command == "drop":
            drop_table()
        elif command == "import":
            import_table()
        elif command == "customers":
            import_customers()
        elif command == "order":
            generate_order()
        else:
            print("invalid argument, please run script with either create,drop,or import")


