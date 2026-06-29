from flask import Flask, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from config import config

# Initialize extensions
db = SQLAlchemy()

def create_app(config_name='default'):
    """Application factory pattern"""
    app = Flask(__name__)
    
    # Load configuration
    app.config.from_object(config[config_name])
    config[config_name].init_app(app)
    
    # Set secret key for sessions
    app.secret_key = app.config.get('SECRET_KEY', 'dev-secret-key')
    
    # Initialize extensions
    db.init_app(app)
    
    # Register blueprints
    from app.routes.invoice_routes import invoice_bp
    from app.routes.pdf_routes import pdf_bp
    from app.routes.admin_routes import admin_bp
    
    app.register_blueprint(invoice_bp)
    app.register_blueprint(pdf_bp)
    app.register_blueprint(admin_bp)
    
    # Root route - redirect to invoice creation
    @app.route('/')
    def index():
        """Redirect to invoice creation page"""
        return redirect(url_for('invoice.create_form'))
    
    # Create database tables
    with app.app_context():
        from app.models.setting_model import Setting
        db.create_all()
    
    return app
