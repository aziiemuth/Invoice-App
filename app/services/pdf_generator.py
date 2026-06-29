from flask import render_template, current_app
from weasyprint import HTML, CSS
from weasyprint.text.fonts import FontConfiguration
import os
from app.utils.helpers import sanitize_filename

class PDFGenerator:
    """Service for generating PDF from HTML templates"""
    
    @staticmethod
    def generate_invoice_pdf(invoice, company_info):
        """
        Generate PDF from invoice data
        
        Args:
            invoice: Invoice model instance
            company_info: Dictionary containing company information
            
        Returns:
            tuple: (pdf_bytes, filename)
        """
        try:
            # Render HTML template
            html_content = render_template(
                'invoice/pdf_template.html',
                invoice=invoice,
                company_info=company_info,
                company_name=company_info.get('name'),
                company_address=company_info.get('address'),
                company_phone=company_info.get('phone'),
                company_email=company_info.get('email'),
                company_website=company_info.get('website'),
                currency=company_info.get('currency', 'IDR')
            )
            
            # Configure fonts
            font_config = FontConfiguration()
            
            # Generate PDF - FIXED: Correct WeasyPrint usage
            # Create HTML object from string
            html_obj = HTML(string=html_content)
            
            # Write PDF without font_config parameter (compatibility fix)
            pdf = html_obj.write_pdf()
            
            # Generate filename
            filename = sanitize_filename(f"{invoice.invoice_number}.pdf")
            
            return pdf, filename
            
        except Exception as e:
            import traceback
            error_detail = traceback.format_exc()
            print(f"PDF Generation Error: {error_detail}")
            raise Exception(f"Error generating PDF: {str(e)}")
    
    @staticmethod
    def save_pdf(pdf_bytes, filename):
        """
        Save PDF to output directory
        
        Args:
            pdf_bytes: PDF binary data
            filename: Name of the file
            
        Returns:
            str: Full path to saved file
        """
        try:
            output_dir = current_app.config['PDF_OUTPUT_DIR']
            filepath = os.path.join(output_dir, filename)
            
            with open(filepath, 'wb') as f:
                f.write(pdf_bytes)
            
            return filepath
            
        except Exception as e:
            raise Exception(f"Error saving PDF: {str(e)}")
    
    @staticmethod
    def generate_and_save(invoice, company_info):
        """
        Generate and save PDF in one operation
        
        Args:
            invoice: Invoice model instance
            company_info: Dictionary containing company information
            
        Returns:
            tuple: (filepath, filename)
        """
        pdf_bytes, filename = PDFGenerator.generate_invoice_pdf(invoice, company_info)
        filepath = PDFGenerator.save_pdf(pdf_bytes, filename)
        return filepath, filename
