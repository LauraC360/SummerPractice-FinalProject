import os, requests
from flask import Flask, request, jsonify
from extensions import db, attach_metrics, ORDER_COUNT, REQUEST_COUNT
from models import Order
from schemas import OrderCreateSchema
from sqlalchemy.exc import SQLAlchemyError

DB_URL = os.getenv("DATABASE_URL", "postgresql+psycopg2://postgres:postgres@postgres:5432/ecomdb")
PRODUCT_SERVICE_URL = os.getenv("PRODUCT_SERVICE_URL", "http://product-service:5001")
PORT = int(os.getenv("PORT", 5002))

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = DB_URL
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)
attach_metrics(app)

@app.before_first_request
def create_tables():
    db.create_all()

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok'})

@app.route('/orders', methods=['POST'])
def create_order():
    data = request.get_json() or {}
    errors = OrderCreateSchema().validate(data)
    if errors:
        return jsonify({'errors': errors}), 400

    # Validate items by calling product-service
    items = data['items']
    total = 0.0
    # simple: fetch each product to confirm price/stock
    for it in items:
        pid = it['product_id']
        r = requests.get(f"{PRODUCT_SERVICE_URL}/products/{pid}", timeout=5)
        if r.status_code != 200:
            return jsonify({'error': f'product {pid} not found'}), 404
        p = r.json()
        if p.get('stock', 0) < it['qty']:
            return jsonify({'error': f'product {pid} insufficient stock'}), 400
        # Use price provided by product service to avoid client tampering
        it['price'] = p['price']
        total += float(p['price']) * int(it['qty'])

    # OPTIONAL: call product-service to decrement stock (simple approach)
    # In production you’d want a transactional / idempotent reserve API
    for it in items:
        pid = it['product_id']
        payload = {'stock_delta': -int(it['qty'])}
        # expects product service to support PATCH /products/<id>/stock or similar
        try:
            r = requests.patch(f"{PRODUCT_SERVICE_URL}/products/{pid}/stock", json=payload, timeout=5)
            if r.status_code not in (200,204):
                # rollback or compensate - omitted for brevity
                pass
        except Exception:
            pass

    # order record
    try:
        ord = Order(user_email=data['user_email'], items=items, total=total)
        db.session.add(ord)
        db.session.commit()
        ORDER_COUNT.inc()
        REQUEST_COUNT.labels(method='POST', endpoint='/orders', http_status='201').inc()
        return jsonify({'id': ord.id, 'total': ord.total}), 201
    except SQLAlchemyError as e:
        db.session.rollback()
        return jsonify({'error': 'db error', 'msg': str(e)}), 500

@app.route('/orders', methods=['GET'])
def list_orders():
    orders = Order.query.order_by(Order.created_at.desc()).all()
    REQUEST_COUNT.labels(method='GET', endpoint='/orders', http_status='200').inc()
    return jsonify([{
        'id': o.id,
        'user_email': o.user_email,
        'total': o.total,
        'items': o.items,
        'created_at': o.created_at.isoformat()
    } for o in orders])

@app.route('/orders/<int:order_id>', methods=['GET'])
def get_order(order_id):
    o = Order.query.get_or_404(order_id)
    REQUEST_COUNT.labels(method='GET', endpoint='/orders/<id>', http_status='200').inc()
    return jsonify({
        'id': o.id,
        'user_email': o.user_email,
        'total': o.total,
        'items': o.items,
        'created_at': o.created_at.isoformat()
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=PORT)