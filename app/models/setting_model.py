from app import db
from datetime import datetime

class Setting(db.Model):
    """Setting model for storing application configurations"""
    
    __tablename__ = 'settings'
    
    id = db.Column(db.Integer, primary_key=True)
    key = db.Column(db.String(100), unique=True, nullable=False)
    value = db.Column(db.Text, nullable=True)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __init__(self, **kwargs):
        super(Setting, self).__init__(**kwargs)
        
    def __repr__(self):
        return f'<Setting {self.key}={self.value}>'
