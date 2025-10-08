# models.py
from extensions import db
from datetime import datetime

class Order(db.Model):
    __tablename__ = 'orders'
    id = db.Column(db.Integer, primary_key=True)
    user_email = db.Column(db.String(200), nullable=False)
    items = db.Column(db.JSON, nullable=False)  # list of {product_id, qty, price}
    total = db.Column(db.Float, nullable=False)
    status = db.Column(db.String(50), default='created')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)