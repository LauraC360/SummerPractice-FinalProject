# app.py
import os, datetime
from flask import Flask, request, jsonify
from flask_cors import CORS
from werkzeug.security import generate_password_hash, check_password_hash
import jwt
from extensions import db, attach_metrics, REQUEST_COUNT
from models import User
from schemas import SignupSchema, LoginSchema
from sqlalchemy.exc import SQLAlchemyError

DB_URL = os.getenv("DATABASE_URL", "postgresql+psycopg2://postgres:postgres@postgres:5432/ecomdb")
SECRET_KEY = os.getenv("SECRET_KEY", "devsecret")
PORT = int(os.getenv("PORT", 5003))

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})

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

@app.route('/signup', methods=['POST'])
def signup():
    data = request.get_json() or {}
    errors = SignupSchema().validate(data)
    if errors:
        return jsonify({'errors': errors}), 400
    email = data['email']
    password = data['password']
    if User.query.filter_by(email=email).first():
        return jsonify({'error': 'user exists'}), 400
    try:
        user = User(email=email, password_hash=generate_password_hash(password))
        db.session.add(user)
        db.session.commit()
        REQUEST_COUNT.labels(method='POST', endpoint='/signup', http_status='201').inc()
        return jsonify({'id': user.id, 'email': user.email}), 201
    except SQLAlchemyError as e:
        db.session.rollback()
        return jsonify({'error': 'db error', 'msg': str(e)}), 500

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json() or {}
    errors = LoginSchema().validate(data)
    if errors:
        return jsonify({'errors': errors}), 400
    email = data['email']; password = data['password']
    user = User.query.filter_by(email=email).first()
    if not user or not check_password_hash(user.password_hash, password):
        return jsonify({'error': 'invalid credentials'}), 401
    payload = {
        'sub': user.id,
        'email': user.email,
        'exp': datetime.datetime.utcnow() + datetime.timedelta(hours=6)
    }
    token = jwt.encode(payload, SECRET_KEY, algorithm='HS256')
    REQUEST_COUNT.labels(method='POST', endpoint='/login', http_status='200').inc()
    return jsonify({'token': token})

@app.route('/me', methods=['GET'])
def me():
    auth = request.headers.get('Authorization', '')
    if not auth.startswith('Bearer '):
        return jsonify({'error': 'missing token'}), 401
    token = auth.split(' ',1)[1]
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
    except Exception as e:
        return jsonify({'error': 'invalid token', 'msg': str(e)}), 401
    return jsonify({'id': payload['sub'], 'email': payload['email']})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=PORT)