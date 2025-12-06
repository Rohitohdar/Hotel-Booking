from flask import Flask, render_template, redirect, url_for, flash, request
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from models import db, User, Restaurant, Menu, Order, Feedback
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-change-this' # In prod, use environment variable
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///dinexpress.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
login_manager = LoginManager()
login_manager.login_view = 'login'
login_manager.init_app(app)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Context Processor for strict role checks in templates if needed
@app.context_processor
def inject_user():
    return dict(user=current_user)

# --- Routes ---

@app.route('/')
def index():
    restaurants = Restaurant.query.all()
    return render_template('index.html', restaurants=restaurants)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        user = User.query.filter_by(email=email).first()
        if user and check_password_hash(user.password_hash, password):
            login_user(user)
            if user.role == 'admin':
                return redirect(url_for('admin_dashboard'))
            elif user.role == 'owner':
                return redirect(url_for('owner_dashboard'))
            else:
                return redirect(url_for('customer_dashboard'))
        flash('Invalid email or password', 'error')
    return render_template('login.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        role = request.form.get('role') # validate strictly in production
        
        # Simple validation
        user = User.query.filter_by(email=email).first()
        if user:
            flash('Email already exists', 'error')
            return redirect(url_for('signup'))
            
        new_user = User(
            username=username, 
            email=email, 
            role=role, 
            password_hash=generate_password_hash(password, method='scrypt')
        )
        db.session.add(new_user)
        db.session.commit()
        
        login_user(new_user)
        if role == 'owner':
            # Create a placeholder restaurant for the owner
            new_restaurant = Restaurant(owner_id=new_user.id, name=f"{username}'s Restaurant")
            db.session.add(new_restaurant)
            db.session.commit()
            return redirect(url_for('owner_dashboard'))
        elif role == 'admin':
             return redirect(url_for('admin_dashboard'))
        
        return redirect(url_for('customer_dashboard'))
    return render_template('signup.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))

# --- Dashboards ---

@app.route('/dashboard/customer')
@login_required
def customer_dashboard():
    if current_user.role != 'customer': return redirect(url_for('index'))
    return render_template('customer_dashboard.html')

@app.route('/dashboard/owner')
@login_required
def owner_dashboard():
    if current_user.role != 'owner': return redirect(url_for('index'))
    return render_template('owner_dashboard.html')

@app.route('/dashboard/admin')
@login_required
def admin_dashboard():
    if current_user.role != 'admin': return redirect(url_for('index'))
    return render_template('admin_dashboard.html')

# --- Initialization ---
if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        # Create a default admin if not exists
        if not User.query.filter_by(role='admin').first():
            admin = User(
                username='admin', 
                email='admin@dinexpress.com', 
                role='admin', 
                password_hash=generate_password_hash('admin123', method='scrypt')
            )
            db.session.add(admin)
            db.session.commit()
            print("Admin user created: admin@dinexpress.com / admin123")
            
    app.run(debug=True)
