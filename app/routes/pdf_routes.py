from flask import Blueprint
from app.controllers.pdf_controller import PDFController

# Create blueprint
pdf_bp = Blueprint('pdf', __name__, url_prefix='/pdf')

# Routes
@pdf_bp.route('/generate/<int:invoice_id>', methods=['GET'])
def generate(invoice_id):
    """Generate and download PDF"""
    return PDFController.generate_pdf(invoice_id)

@pdf_bp.route('/preview/<int:invoice_id>', methods=['GET'])
def preview(invoice_id):
    """Preview PDF in browser"""
    return PDFController.preview_pdf(invoice_id)
