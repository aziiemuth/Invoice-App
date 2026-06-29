from flask import Blueprint, render_template, request, redirect, url_for, session, flash, jsonify
from functools import wraps
from app.models.invoice_model import Invoice
from app.models.setting_model import Setting
from app import db
from datetime import datetime

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

# Decorator untuk proteksi route admin
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        # Check if user is logged in
        if 'admin_logged_in' not in session or not session.get('admin_logged_in'):
            flash('Anda harus login terlebih dahulu untuk mengakses halaman admin!', 'warning')
            # Redirect to login page
            return redirect(url_for('admin.login'))
        return f(*args, **kwargs)
    return decorated_function

@admin_bp.route('/login', methods=['GET', 'POST'])
def login():
    """Admin login page"""
    # If already logged in, redirect to dashboard
    if session.get('admin_logged_in'):
        return redirect(url_for('admin.dashboard'))
    
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        from flask import current_app
        
        # Simple authentication (in production, use hashed passwords)
        if (username == current_app.config['ADMIN_USERNAME'] and 
            password == current_app.config['ADMIN_PASSWORD']):
            session['admin_logged_in'] = True
            session['admin_username'] = username
            session.permanent = True  # Make session permanent
            flash('Login berhasil! Selamat datang di Admin Dashboard.', 'success')
            return redirect(url_for('admin.dashboard'))
        else:
            flash('Username atau password salah!', 'danger')
    
    return render_template('admin/login.html')

@admin_bp.route('/logout')
@login_required
def logout():
    """Admin logout"""
    # Clear all session data
    session.clear()
    flash('Anda telah logout. Terima kasih!', 'success')
    return redirect(url_for('admin.login'))

@admin_bp.route('/dashboard')
@login_required
def dashboard():
    """Admin dashboard with transaction logs"""
    # Get filter parameters
    status_filter = request.args.get('status', '')
    search_query = request.args.get('search', '')
    page = request.args.get('page', 1, type=int)
    per_page = 5  # 5 items per page
    
    # Base query
    query = Invoice.query
    
    # Apply filters
    if status_filter:
        query = query.filter(Invoice.payment_status == status_filter)
    
    if search_query:
        query = query.filter(
            db.or_(
                Invoice.client_name.ilike(f'%{search_query}%'),
                Invoice.invoice_number.ilike(f'%{search_query}%')
            )
        )
    
    # Order by date descending (newest first) and paginate
    pagination = query.order_by(Invoice.invoice_date.desc()).paginate(
        page=page, 
        per_page=per_page, 
        error_out=False
    )
    
    invoices = pagination.items
    
    # Calculate statistics (from all data, not just current page)
    total_invoices = Invoice.query.count()
    total_revenue = db.session.query(db.func.sum(Invoice.total_amount)).scalar() or 0
    paid_count = Invoice.query.filter_by(payment_status='Paid').count()
    pending_count = Invoice.query.filter_by(payment_status='Pending').count()
    
    return render_template('admin/dashboard.html',
                         invoices=invoices,
                         pagination=pagination,
                         total_invoices=total_invoices,
                         total_revenue=total_revenue,
                         paid_count=paid_count,
                         pending_count=pending_count,
                         status_filter=status_filter,
                         search_query=search_query)

@admin_bp.route('/api/stats')
@login_required
def get_stats():
    """API endpoint for dashboard statistics"""
    total_invoices = Invoice.query.count()
    total_revenue = db.session.query(db.func.sum(Invoice.total_amount)).scalar() or 0
    paid_count = Invoice.query.filter_by(payment_status='Paid').count()
    pending_count = Invoice.query.filter_by(payment_status='Pending').count()
    
    return jsonify({
        'total_invoices': total_invoices,
        'total_revenue': float(total_revenue),
        'paid_count': paid_count,
        'pending_count': pending_count
    })

@admin_bp.route('/delete/<int:invoice_id>', methods=['POST'])
@login_required
def delete_invoice(invoice_id):
    """Delete invoice"""
    try:
        invoice = Invoice.query.get_or_404(invoice_id)
        invoice_number = invoice.invoice_number
        
        # Delete invoice (cascade will delete items)
        db.session.delete(invoice)
        db.session.commit()
        
        flash(f'Invoice {invoice_number} berhasil dihapus!', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Gagal menghapus invoice: {str(e)}', 'danger')
    
    return redirect(url_for('admin.dashboard'))

@admin_bp.route('/reset-all-data', methods=['POST'])
@login_required
def reset_all_data():
    """Delete all invoices and items from database"""
    try:
        # Count before delete
        total_invoices = Invoice.query.count()
        
        # Delete all invoice items first
        from app.models.invoice_model import InvoiceItem
        InvoiceItem.query.delete()
        
        # Delete all invoices
        Invoice.query.delete()
        
        # Commit changes
        db.session.commit()
        
        flash(f'✅ Berhasil menghapus {total_invoices} invoice dari database!', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'❌ Gagal menghapus data: {str(e)}', 'danger')
    
    return redirect(url_for('admin.dashboard'))

@admin_bp.route('/settings', methods=['GET', 'POST'])
@login_required
def settings():
    """Admin settings page"""
    from flask import current_app
    from app.utils.helpers import get_setting
    
    # List of valid setting keys
    setting_keys = [
        'COMPANY_NAME', 'COMPANY_ADDRESS', 'COMPANY_PHONE', 
        'COMPANY_EMAIL', 'COMPANY_WEBSITE', 'INVOICE_PREFIX',
        'PAYMENT_BANK_NAME', 'PAYMENT_BANK_ACCOUNT', 'PAYMENT_BANK_OWNER',
        'PAYMENT_EWALLET_NAME', 'PAYMENT_EWALLET_NUMBER', 'PAYMENT_EWALLET_OWNER'
    ]
    
    if request.method == 'POST':
        try:
            for key in setting_keys:
                value = request.form.get(key)
                if value is not None:
                    setting = Setting.query.filter_by(key=key).first()
                    if setting:
                        setting.value = value
                    else:
                        setting = Setting(key=key, value=value)
                        db.session.add(setting)
            
            db.session.commit()
            flash('Pengaturan berhasil disimpan!', 'success')
        except Exception as e:
            db.session.rollback()
            flash(f'Gagal menyimpan pengaturan: {str(e)}', 'danger')
            
        return redirect(url_for('admin.settings'))
        
    # GET method: build current settings dictionary
    current_settings = {}
    for key in setting_keys:
        current_settings[key] = get_setting(key, default_value=current_app.config.get(key, ''))
        
    return render_template('admin/settings.html', settings=current_settings)
