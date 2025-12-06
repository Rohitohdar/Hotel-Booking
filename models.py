from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import datetime

db = SQLAlchemy()

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128))
    role = db.Column(db.String(20), nullable=False)  # 'customer', 'owner', 'admin'
    phone = db.Column(db.String(20))
    is_frequent_customer = db.Column(db.Boolean, default=False)
    
    # Relationships
    restaurant = db.relationship('Restaurant', backref='owner', uselist=False)
    orders = db.relationship('Order', backref='customer', lazy=True)

class Restaurant(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    owner_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    name = db.Column(db.String(100), nullable=False)
    location = db.Column(db.String(100))
    cuisine = db.Column(db.String(50))
    image_url = db.Column(db.String(200)) # Placeholder URL
    table_count = db.Column(db.Integer, default=10)
    commission_rate = db.Column(db.Float, default=0.05)
    
    menus = db.relationship('Menu', backref='restaurant', lazy=True)
    orders = db.relationship('Order', backref='restaurant', lazy=True)

class Menu(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    restaurant_id = db.Column(db.Integer, db.ForeignKey('restaurant.id'), nullable=False)
    name = db.Column(db.String(80), nullable=False)
    description = db.Column(db.String(200))
    price = db.Column(db.Float, nullable=False)
    prep_time = db.Column(db.Integer) # in minutes
    is_festive_special = db.Column(db.Boolean, default=False)
    image_url = db.Column(db.String(200))

class Order(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    customer_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    restaurant_id = db.Column(db.Integer, db.ForeignKey('restaurant.id'), nullable=False)
    status = db.Column(db.String(20), default='pending') # pending, preparing, ready, completed, cancelled
    total_amount = db.Column(db.Float, nullable=False)
    discount_applied = db.Column(db.Float, default=0.0)
    payment_status = db.Column(db.String(20), default='pending') # pending, partial, full
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Helper to calculate platform fee
    def platform_fee(self):
        return self.total_amount * 0.05

class Feedback(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    order_id = db.Column(db.Integer, db.ForeignKey('order.id'), nullable=False)
    customer_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    rating = db.Column(db.Integer)
    comment = db.Column(db.String(200))

