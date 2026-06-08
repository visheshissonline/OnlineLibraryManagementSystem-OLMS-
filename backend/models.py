from datetime import datetime         
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class User(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100), nullable=False)

    email = db.Column(db.String(120), unique=True, nullable=False)

    password = db.Column(db.String(100), nullable=False)

    role = db.Column(db.String(20), default="user")

    def __repr__(self):
        return f"<User {self.name}>"


class Book(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    title = db.Column(db.String(200), nullable=False)

    author = db.Column(db.String(100), nullable=False)

    isbn = db.Column(db.String(50), unique=True)

    available = db.Column(db.Boolean, default=True)

    borrow_date = db.Column(db.DateTime, nullable=True)

    due_date = db.Column(db.DateTime, nullable=True)

    fine = db.Column(db.Float, default=0)

    def __repr__(self):
        return f"<Book {self.title}>"