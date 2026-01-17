from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Student(db.Model):
    id = db.Column(db.Integer,primary_key=True)
    name = db.Column(db.String(100))
    email = db.Column(db.String(120))
    course = db.Column(db.String(100))
    age = db.Column(db.Integer)
    date_joined = db.Column(db.DateTime,default=datetime.utcnow)