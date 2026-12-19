from flask import Flask
from src.api.orders import bp as orders_bp
from src.api.customers import bp as customers_bp

def create_app():
    app = Flask(__name__)
    app.register_blueprint(orders_bp, url_prefix="/api/orders")
    app.register_blueprint(customers_bp, url_prefix="/api/customers")
    return app
