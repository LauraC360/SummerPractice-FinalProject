# app.py
import boto3
from botocore.exceptions import NoCredentialsError
import os, time, functools
from flask import Flask, request, jsonify, abort
from flask_cors import CORS
from extensions import db, attach_metrics, REQUEST_COUNT, REQUEST_LATENCY
from models import Product
from schemas import ProductCreateSchema, ProductUpdateSchema, ProductOutSchema
from sqlalchemy.exc import SQLAlchemyError

DB_URL = os.environ["DATABASE_URL"]
PORT = int(os.getenv("PORT", 5001))

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})

app.config['SQLALCHEMY_DATABASE_URI'] = DB_URL
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

# helper: metric wrapper
def instrument(endpoint):
    def decorator(f):
        @functools.wraps(f)
        def wrapped(*args, **kwargs):
            start = time.time()
            try:
                result = f(*args, **kwargs)
                status = result[1] if isinstance(result, tuple) else 200
                return result
            finally:
                REQUEST_LATENCY.labels(endpoint=endpoint).observe(time.time() - start)
                # can't reliably get status here in finally; increment in responses where appropriate
        return wrapped
    return decorator

@app.before_first_request
def create_tables():
    db.create_all()

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok'})

@app.route('/products', methods=['GET'])
def list_products():
    products = Product.query.all()
    out = ProductOutSchema(many=True).dump(products)
    REQUEST_COUNT.labels(method='GET', endpoint='/products', http_status='200').inc()
    return jsonify(out)

@app.route('/products/<int:product_id>', methods=['GET'])
def get_product(product_id):
    p = Product.query.get_or_404(product_id)
    REQUEST_COUNT.labels(method='GET', endpoint='/products/<id>', http_status='200').inc()
    return jsonify(ProductOutSchema().dump(p))

@app.route('/products', methods=['POST'])
def create_product():
    data = request.get_json() or {}
    errors = ProductCreateSchema().validate(data)
    if errors:
        return jsonify({'errors': errors}), 400
    try:
        p = Product(
            name=data['name'],
            description=data.get('description'),
            price=float(data['price']),
            stock=int(data.get('stock', 0)),
            image_url=data.get('image_url')  # just store the public URL
        )
        db.session.add(p)
        db.session.commit()
        REQUEST_COUNT.labels(method='POST', endpoint='/products', http_status='201').inc()
        return jsonify({'id': p.id}), 201
    except SQLAlchemyError as e:
        db.session.rollback()
        return jsonify({'error': 'db error', 'msg': str(e)}), 500

@app.route('/products/<int:product_id>', methods=['PUT'])
def update_product(product_id):
    p = Product.query.get_or_404(product_id)
    data = request.get_json() or {}
    errors = ProductUpdateSchema().validate(data)
    if errors:
        return jsonify({'errors': errors}), 400
    try:
        if 'name' in data: p.name = data['name']
        if 'description' in data: p.description = data['description']
        if 'price' in data: p.price = float(data['price'])
        if 'stock' in data: p.stock = int(data['stock'])
        if 'image_url' in data: p.image_url = data['image_url']  # update the URL
        db.session.commit()
        REQUEST_COUNT.labels(method='PUT', endpoint='/products/<id>', http_status='200').inc()
        return jsonify({'id': p.id})
    except SQLAlchemyError as e:
        db.session.rollback()
        return jsonify({'error': 'db error', 'msg': str(e)}), 500

@app.route('/products/<int:product_id>', methods=['DELETE'])
def delete_product(product_id):
    p = Product.query.get_or_404(product_id)
    try:
        db.session.delete(p)
        db.session.commit()
        REQUEST_COUNT.labels(method='DELETE', endpoint='/products/<id>', http_status='204').inc()
        return '', 204
    except SQLAlchemyError as e:
        db.session.rollback()
        return jsonify({'error': 'db error', 'msg': str(e)}), 500

@app.route('/products/<int:product_id>/stock', methods=['PATCH'])
def change_stock(product_id):
    p = Product.query.get_or_404(product_id)
    data = request.get_json() or {}
    delta = int(data.get('stock_delta', 0))
    p.stock = max(0, p.stock + delta)
    db.session.commit()
    REQUEST_COUNT.labels(method='PATCH', endpoint='/products/<id>/stock', http_status='200').inc()
    return jsonify({'id': p.id, 'stock': p.stock})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=PORT)
