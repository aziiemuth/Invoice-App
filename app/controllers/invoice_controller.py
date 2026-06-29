from flask import render_template, request, jsonify, current_app
from app import db
from app.models.invoice_model import Invoice, InvoiceItem
from app.utils.helpers import generate_invoice_number, calculate_tax, calculate_total, get_setting
from datetime import datetime

class InvoiceController:
    """Controller for invoice operations"""
    
    @staticmethod
    def create_invoice_form():
        """Display invoice creation form"""
        return render_template('invoice/create.html')
    
    @staticmethod
    def create_invoice():
        """Create new invoice from form data"""
        try:
            data = request.get_json()
            
            # Generate invoice number
            invoice_number = generate_invoice_number(get_setting('INVOICE_PREFIX'))
            
            # Parse dates
            invoice_date = datetime.strptime(data.get('invoice_date'), '%Y-%m-%d')
            due_date = None
            if data.get('due_date'):
                due_date = datetime.strptime(data.get('due_date'), '%Y-%m-%d')
            
            # Calculate financial details
            subtotal = float(data.get('subtotal', 0))
            tax_rate = float(data.get('tax_rate', current_app.config['DEFAULT_TAX_RATE']))
            discount_amount = float(data.get('discount_amount', 0))
            
            tax_amount = calculate_tax(subtotal, tax_rate)
            total_amount = calculate_total(subtotal, tax_amount, discount_amount)
            
            # Create invoice
            invoice = Invoice(
                invoice_number=invoice_number,
                business_category=data.get('business_category'),
                invoice_date=invoice_date,
                due_date=due_date,
                client_name=data.get('client_name'),
                client_email=data.get('client_email'),
                client_phone=data.get('client_phone'),
                client_address=data.get('client_address'),
                subtotal=subtotal,
                tax_rate=tax_rate,
                tax_amount=tax_amount,
                discount_amount=discount_amount,
                total_amount=total_amount,
                payment_status=data.get('payment_status', 'Pending'),
                payment_method=data.get('payment_method'),
                payment_notes=data.get('payment_notes')
            )
            
            # Add invoice items
            for item_data in data.get('items', []):
                item = InvoiceItem(
                    description=item_data.get('description'),
                    quantity=int(item_data.get('quantity', 1)),
                    unit_price=float(item_data.get('unit_price', 0)),
                    amount=float(item_data.get('amount', 0))
                )
                invoice.items.append(item)
            
            # Save to database
            db.session.add(invoice)
            db.session.commit()
            
            return jsonify({
                'success': True,
                'message': 'Invoice created successfully',
                'invoice_id': invoice.id,
                'invoice_number': invoice.invoice_number
            }), 201
            
        except Exception as e:
            db.session.rollback()
            return jsonify({
                'success': False,
                'message': f'Error creating invoice: {str(e)}'
            }), 400
    
    @staticmethod
    def preview_invoice(invoice_id):
        """Display invoice preview"""
        invoice = Invoice.query.get_or_404(invoice_id)
        
        return render_template('invoice/preview.html', 
                             invoice=invoice,
                             company_name=get_setting('COMPANY_NAME'),
                             company_address=get_setting('COMPANY_ADDRESS'),
                             company_phone=get_setting('COMPANY_PHONE'),
                             company_email=get_setting('COMPANY_EMAIL'),
                             company_website=get_setting('COMPANY_WEBSITE'),
                             payment_bank_name=get_setting('PAYMENT_BANK_NAME', 'SeaBank Indonesia'),
                             payment_bank_account=get_setting('PAYMENT_BANK_ACCOUNT', '9013 9962 2645'),
                             payment_bank_owner=get_setting('PAYMENT_BANK_OWNER', 'Sholeh \'Aathif'),
                             payment_ewallet_name=get_setting('PAYMENT_EWALLET_NAME', 'DANA / ShopeePay'),
                             payment_ewallet_number=get_setting('PAYMENT_EWALLET_NUMBER', '087864444181'),
                             payment_ewallet_owner=get_setting('PAYMENT_EWALLET_OWNER', 'Sholeh \'Aathif'),
                             currency=current_app.config['CURRENCY'])
    
    @staticmethod
    def get_invoice(invoice_id):
        """Get invoice data as JSON"""
        invoice = Invoice.query.get_or_404(invoice_id)
        return jsonify({
            'success': True,
            'invoice': invoice.to_dict()
        })
    
    @staticmethod
    def list_invoices():
        """List all invoices"""
        invoices = Invoice.query.order_by(Invoice.created_at.desc()).all()
        return jsonify({
            'success': True,
            'invoices': [invoice.to_dict() for invoice in invoices]
        })
