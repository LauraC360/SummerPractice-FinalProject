# extensions.py
from flask_sqlalchemy import SQLAlchemy
from prometheus_client import Counter, Histogram, make_wsgi_app
from werkzeug.middleware.dispatcher import DispatcherMiddleware

db = SQLAlchemy()

# # Prometheus metrics
# REQUEST_COUNT = Counter('product_http_requests_total', 'Total HTTP requests (product)', ['method', 'endpoint', 'http_status'])
# REQUEST_LATENCY = Histogram('product_request_latency_seconds', 'Request latency (s)', ['endpoint'])

# def attach_metrics(app):
#     # expose /metrics via WSGI dispatcher so flask still handles routes
#     app.wsgi_app = DispatcherMiddleware(app.wsgi_app, {
#         '/metrics': make_wsgi_app()
#     })
