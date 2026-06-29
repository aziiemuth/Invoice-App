from datetime import datetime
import re

def generate_invoice_number(prefix="INV"):
    """Generate unique invoice number based on timestamp"""
    timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
    return f"{prefix}-{timestamp}"

def format_currency(amount, currency="IDR"):
    """Format amount as currency"""
    if currency == "IDR":
        return f"Rp {amount:,.0f}"
    return f"{currency} {amount:,.2f}"

def format_date(date_obj, format_str='%d %B %Y'):
    """Format date object to string"""
    if isinstance(date_obj, str):
        try:
            date_obj = datetime.strptime(date_obj, '%Y-%m-%d')
        except ValueError:
            return date_obj
    return date_obj.strftime(format_str)

def calculate_tax(amount, tax_rate):
    """Calculate tax amount"""
    return (amount * tax_rate) / 100

def calculate_total(subtotal, tax_amount, discount=0):
    """Calculate total amount"""
    return subtotal + tax_amount - discount

def validate_email(email):
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def sanitize_filename(filename):
    """Sanitize filename for safe file system usage"""
    return re.sub(r'[^\w\-_.]', '_', filename)

def get_setting(key, default_value=None):
    """Get a setting from database, fallback to config or default_value"""
    from flask import current_app
    from app.models.setting_model import Setting
    
    # Check if app context exists
    try:
        # Try database first
        setting = Setting.query.filter_by(key=key).first()
        if setting and setting.value is not None:
            # Simple type conversion based on expected types
            if default_value is not None and isinstance(default_value, (int, float)):
                try:
                    return type(default_value)(setting.value)
                except ValueError:
                    pass
            return setting.value
    except Exception:
        # DB not ready or outside context
        pass
        
    # Fallback to app config
    try:
        if key in current_app.config:
            return current_app.config[key]
    except Exception:
        pass
        
    return default_value
