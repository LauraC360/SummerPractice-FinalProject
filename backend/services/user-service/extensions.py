# extensions.py
from flask_sqlalchemy import SQLAlchemy
from prometheus_client import Counter, make_wsgi_app
from werkzeug.middleware.dispatcher import DispatcherMiddleware

db = SQLAlchemy()
REQUEST_COUNT = Counter('user_http_requests_total', 'User service HTTP requests', ['method', 'endpoint', 'http_status'])

# def attach_metrics(app):
#     app.wsgi_app = DispatcherMiddleware(app.wsgi_app, {
#         '/metrics': make_wsgi_app()
#     })