from db import db
from app import app 
from models import Category,Product, Customer
import sys
import csv 
def create_table():
    with app.app_context():
        db.create_all()

def drop_table():
    with app.app_context():
        db.drop_all()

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
        else:
            print("invalid argument, please run script with either create,drop,or import")


