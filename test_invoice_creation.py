"""
Test script to debug invoice creation
Run this while Flask server is STOPPED
"""
from app import create_app, db
from app.models.invoice_model import Invoice, InvoiceItem
from datetime import datetime

# Create app context
app = create_app()

with app.app_context():
    print("="*60)
    print("TESTING INVOICE CREATION")
    print("="*60)
    
    # Check database columns
    print("\n1. Checking Invoice table columns:")
    for col in Invoice.__table__.columns:
        print(f"   - {col.name}: {col.type}")
    
    # Test data (simulating form submission)
    test_data = {
        'business_category': 'website_it',
        'invoice_date': '2026-01-12',
        'due_date': '2026-02-12',
        'client_name': 'Test Client',
        'client_email': 'test@example.com',
        'client_phone': '08123456789',
        'client_address': 'Test Address',
        'subtotal': 5000000,
        'tax_rate': 11,
        'discount_amount': 0,
        'payment_status': 'Pending',
        'payment_method': 'Bank Transfer',
        'payment_notes': 'Test notes',
        'items': [
            {
                'description': 'Test Item 1',
                'quantity': 1,
                'unit_price': 5000000,
                'amount': 5000000
            }
        ]
    }
    
    print("\n2. Test data prepared:")
    print(f"   - Category: {test_data['business_category']}")
    print(f"   - Client: {test_data['client_name']}")
    print(f"   - Items: {len(test_data['items'])}")
    
    try:
        print("\n3. Creating invoice...")
        
        # Parse dates
        invoice_date = datetime.strptime(test_data['invoice_date'], '%Y-%m-%d')
        due_date = datetime.strptime(test_data['due_date'], '%Y-%m-%d') if test_data.get('due_date') else None
        
        # Create invoice
        invoice = Invoice(
            invoice_number='TEST-001',
            business_category=test_data['business_category'],
            invoice_date=invoice_date,
            due_date=due_date,
            client_name=test_data['client_name'],
            client_email=test_data['client_email'],
            client_phone=test_data['client_phone'],
            client_address=test_data['client_address'],
            subtotal=test_data['subtotal'],
            tax_rate=test_data['tax_rate'],
            tax_amount=test_data['subtotal'] * test_data['tax_rate'] / 100,
            discount_amount=test_data['discount_amount'],
            total_amount=test_data['subtotal'] + (test_data['subtotal'] * test_data['tax_rate'] / 100),
            payment_status=test_data['payment_status'],
            payment_method=test_data['payment_method'],
            payment_notes=test_data['payment_notes']
        )
        
        print("   Invoice object created")
        
        # Add items
        for item_data in test_data['items']:
            item = InvoiceItem(
                description=item_data['description'],
                quantity=item_data['quantity'],
                unit_price=item_data['unit_price'],
                amount=item_data['amount']
            )
            invoice.items.append(item)
        
        print(f"   Added {len(invoice.items)} items")
        
        # Save to database
        print("\n4. Saving to database...")
        db.session.add(invoice)
        db.session.commit()
        
        print("\n" + "="*60)
        print("✅ SUCCESS! Invoice created successfully!")
        print(f"   Invoice ID: {invoice.id}")
        print(f"   Invoice Number: {invoice.invoice_number}")
        print(f"   Category: {invoice.business_category}")
        print("="*60)
        
    except Exception as e:
        db.session.rollback()
        print("\n" + "="*60)
        print("❌ ERROR OCCURRED!")
        print(f"   Error type: {type(e).__name__}")
        print(f"   Error message: {str(e)}")
        print("\nFull traceback:")
        import traceback
        traceback.print_exc()
        print("="*60)
