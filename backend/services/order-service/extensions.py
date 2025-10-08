# extensions.py
from flask_sqlalchemy import SQLAlchemy
from prometheus_client import Counter, Histogram, make_wsgi_app
from werkzeug.middleware.dispatcher import DispatcherMiddleware

db = SQLAlchemy()
ORDER_COUNT = Counter('orders_created_total', 'Total orders created')
REQUEST_COUNT = Counter('order_http_requests_total', 'Total HTTP requests (order)', ['method', 'endpoint', 'http_status'])
REQUEST_LATENCY = Histogram('order_request_latency_seconds', 'Request latency (s)', ['endpoint'])

def attach_metrics(app):
    app.wsgi_app = DispatcherMiddleware(app.wsgi_app, {
        '/metrics': make_wsgi_app()
    })