from flask import Blueprint
from app.controllers.invoice_controller import InvoiceController

# Create blueprint
invoice_bp = Blueprint('invoice', __name__, url_prefix='/invoice')

# Routes
@invoice_bp.route('/', methods=['GET'])
def index():
    """Home page - redirect to create invoice"""
    return InvoiceController.create_invoice_form()

@invoice_bp.route('/create', methods=['GET'])
def create_form():
    """Display invoice creation form"""
    return InvoiceController.create_invoice_form()

@invoice_bp.route('/create', methods=['POST'])
def create():
    """Create new invoice"""
    return InvoiceController.create_invoice()

@invoice_bp.route('/preview/<int:invoice_id>', methods=['GET'])
def preview(invoice_id):
    """Preview invoice"""
    return InvoiceController.preview_invoice(invoice_id)

@invoice_bp.route('/api/<int:invoice_id>', methods=['GET'])
def get_invoice(invoice_id):
    """Get invoice data as JSON"""
    return InvoiceController.get_invoice(invoice_id)

@invoice_bp.route('/api/list', methods=['GET'])
def list_invoices():
    """List all invoices"""
    return InvoiceController.list_invoices()
