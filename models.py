from sqlalchemy import String, Integer, DECIMAL, ForeignKey
from sqlalchemy.orm import mapped_column, relationship
from db import db
from datetime import datetime as dt

class Product(db.Model):
    __tablename__ = "product"

    id = mapped_column(Integer, primary_key=True)
    name = mapped_column(String)
    price= mapped_column(DECIMAL(10,2))
    available = mapped_column(Integer, default=0)
    category_id = mapped_column(Integer, ForeignKey("categories.id"))
    category = relationship("Category", back_populates="products")


    def __str__(self):
        return f"id:{self.id},name: {self.name},price:{self.price},inventory:{self.available},category:{self.category}"

class Category(db.Model):
    __tablename__ = "categories"

    id = mapped_column(Integer, primary_key=True)
    name = mapped_column(String)
    products = relationship("Product", back_populates="category")

    
class Customer(db.Model):
    __tablename__ = 'customer'

    id = mapped_column(Integer, primary_key=True)
    name = mapped_column(String)
    phone = mapped_column(String)
    order = relationship("Order",back_populates="customer")
    def __str__(self):
        return f"{self.name} {self.phone}"
    
class Order(db.Model):
    __tablename__ = 'order'
    id = mapped_column(Integer, primary_key=True )
    customer_id = mapped_column(Integer,ForeignKey("customer.id"))
    created = db.mapped_column(db.DateTime, nullable=False, default=db.func.now())
    completed = db.mapped_column(db.DateTime, nullable=True, default=None)
    amount = db.mapped_column(db.DECIMAL(6, 2), nullable=True, default=None)

    items= relationship("ProductOrder", back_populates="order")
    customer = relationship("Customer", back_populates="order")

    def estimate(self):
        total = 0
        for item in self.items:  # item is a ProductOrder
            total += item.product.price * item.quantity
        return total
    def complete(self):
        for item in self.items:
            if item.quantity > item.product.available: 
                 raise ValueError(
                    f"Not enough inventory for product '{item.product.name}' "
                    f"(requested {item.quantity}, available {item.product.available})"
                )
        for item in self.items:
            item.product.available -= item.quantit
        self.completed = datetime.now()
        self.amount = self.estimate


class ProductOrder(db.Model):
    __tablename__ = "product_order"
    product_id = db.mapped_column(db.ForeignKey("product.id"), primary_key=True)
    order_id = db.mapped_column(db.ForeignKey("order.id"), primary_key=True)

    quantity = db.mapped_column(db.Integer, nullable=False)
    product = db.relationship("Product")
    order = db.relationship("Order", back_populates="items")



 