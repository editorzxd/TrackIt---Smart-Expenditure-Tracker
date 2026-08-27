from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Expense(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    description = db.Column(db.String(200))
    amount = db.Column(db.Float, nullable=False)
    date = db.Column(db.Date, nullable=False)
    category = db.Column(db.String(50), nullable=False)
    payment_mode = db.Column(db.String(20), nullable=False)
    type = db.Column(db.String(10), nullable=False)
    frequency = db.Column(db.String(20), nullable=True)  # daily / monthly / None
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class RecurringRule(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    description = db.Column(db.String(200))
    amount = db.Column(db.Float, nullable=False)
    category = db.Column(db.String(50))
    payment_mode = db.Column(db.String(20))
    type = db.Column(db.String(10))  # income / expense
    frequency = db.Column(db.String(20))  # daily / monthly
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
