import os
from datetime import timedelta

class Config:
    """Base configuration class"""
    
    # Flask settings
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    
    # Database settings
    BASE_DIR = os.path.abspath(os.path.dirname(__file__))
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        'sqlite:///' + os.path.join(BASE_DIR, 'instance', 'invoice.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # PDF output directory
    PDF_OUTPUT_DIR = os.path.join(BASE_DIR, 'pdf_output')
    
    # Company information
    COMPANY_NAME = "Athiief Dev"
    COMPANY_ADDRESS = "Jl. Belitung No.65, Banyuwangi"
    COMPANY_PHONE = "+62816234185"
    COMPANY_EMAIL = "sholehaathif@gmail.com"
    COMPANY_WEBSITE = "aziiemuth.my.id"
    
    # Tax settings
    DEFAULT_TAX_RATE = 11  # PPN 11%
    
    # Invoice settings
    INVOICE_PREFIX = "INV"
    CURRENCY = "IDR"
    
    # Admin Settings
    ADMIN_USERNAME = 'admin'
    ADMIN_PASSWORD = 'admin'  # Change this in production!
    
    @staticmethod
    def init_app(app):
        """Initialize application with configuration"""
        # Create necessary directories
        os.makedirs(Config.PDF_OUTPUT_DIR, exist_ok=True)
        os.makedirs(os.path.join(Config.BASE_DIR, 'instance'), exist_ok=True)


class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True


class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    # Override with environment variables in production


config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}
