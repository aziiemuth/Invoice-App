from flask import send_file, jsonify, current_app
from app.models.invoice_model import Invoice
from app.services.pdf_generator import PDFGenerator
from app.utils.helpers import get_setting
import io

class PDFController:
    """Controller for PDF operations"""
    
    @staticmethod
    def generate_pdf(invoice_id):
        """Generate and download PDF for invoice"""
        try:
            # Get invoice
            invoice = Invoice.query.get_or_404(invoice_id)
            
            # Prepare company info
            company_info = {
                'name': get_setting('COMPANY_NAME'),
                'address': get_setting('COMPANY_ADDRESS'),
                'phone': get_setting('COMPANY_PHONE'),
                'email': get_setting('COMPANY_EMAIL'),
                'website': get_setting('COMPANY_WEBSITE'),
                'payment_bank_name': get_setting('PAYMENT_BANK_NAME', 'SeaBank Indonesia'),
                'payment_bank_account': get_setting('PAYMENT_BANK_ACCOUNT', '9013 9962 2645'),
                'payment_bank_owner': get_setting('PAYMENT_BANK_OWNER', 'Sholeh \'Aathif'),
                'payment_ewallet_name': get_setting('PAYMENT_EWALLET_NAME', 'DANA / ShopeePay'),
                'payment_ewallet_number': get_setting('PAYMENT_EWALLET_NUMBER', '087864444181'),
                'payment_ewallet_owner': get_setting('PAYMENT_EWALLET_OWNER', 'Sholeh \'Aathif'),
                'currency': current_app.config['CURRENCY']
            }
            
            # Generate PDF
            pdf_bytes, filename = PDFGenerator.generate_invoice_pdf(invoice, company_info)
            
            # Save PDF to output directory
            PDFGenerator.save_pdf(pdf_bytes, filename)
            
            # Return PDF as download
            return send_file(
                io.BytesIO(pdf_bytes),
                mimetype='application/pdf',
                as_attachment=True,
                download_name=filename
            )
            
        except Exception as e:
            return jsonify({
                'success': False,
                'message': f'Error generating PDF: {str(e)}'
            }), 400
    
    @staticmethod
    def preview_pdf(invoice_id):
        """Preview PDF in browser"""
        try:
            # Get invoice
            invoice = Invoice.query.get_or_404(invoice_id)
            
            # Prepare company info
            company_info = {
                'name': get_setting('COMPANY_NAME'),
                'address': get_setting('COMPANY_ADDRESS'),
                'phone': get_setting('COMPANY_PHONE'),
                'email': get_setting('COMPANY_EMAIL'),
                'website': get_setting('COMPANY_WEBSITE'),
                'payment_bank_name': get_setting('PAYMENT_BANK_NAME', 'SeaBank Indonesia'),
                'payment_bank_account': get_setting('PAYMENT_BANK_ACCOUNT', '9013 9962 2645'),
                'payment_bank_owner': get_setting('PAYMENT_BANK_OWNER', 'Sholeh \'Aathif'),
                'payment_ewallet_name': get_setting('PAYMENT_EWALLET_NAME', 'DANA / ShopeePay'),
                'payment_ewallet_number': get_setting('PAYMENT_EWALLET_NUMBER', '087864444181'),
                'payment_ewallet_owner': get_setting('PAYMENT_EWALLET_OWNER', 'Sholeh \'Aathif'),
                'currency': current_app.config['CURRENCY']
            }
            
            # Generate PDF
            pdf_bytes, filename = PDFGenerator.generate_invoice_pdf(invoice, company_info)
            
            # Return PDF for inline viewing
            return send_file(
                io.BytesIO(pdf_bytes),
                mimetype='application/pdf',
                as_attachment=False,
                download_name=filename
            )
            
        except Exception as e:
            return jsonify({
                'success': False,
                'message': f'Error previewing PDF: {str(e)}'
            }), 400
