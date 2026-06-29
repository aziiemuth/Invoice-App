// ===================================
// Invoice System - JavaScript
// ===================================

// Global variables
let itemCount = 0;

// Initialize on page load
document.addEventListener('DOMContentLoaded', function() {
    console.log('Transaction Manager: Initializing...');
    initializeEventListeners();
});

// ===== SMOOTH COUNT ANIMATION =====
function animateCount(element, targetValue, duration = 500) {
    // Parse Indonesian currency properly by removing dots first
    const cleanText = element.textContent.replace(/\./g, '').replace(/[^\d.-]/g, '');
    const startValue = parseFloat(cleanText) || 0;
    
    let startTime = null;
    
    function updateCount(currentTime) {
        if (!startTime) startTime = currentTime;
        
        const elapsed = Math.max(0, currentTime - startTime);
        const progress = Math.min(elapsed / duration, 1);
        
        // Easing function (ease-out)
        const easeProgress = 1 - Math.pow(1 - progress, 3);
        
        const currentValue = startValue + (targetValue - startValue) * easeProgress;
        element.textContent = formatCurrency(Math.round(currentValue));
        
        // Add highlight effect
        if (progress < 1) {
            element.style.transform = 'scale(1.02)';
            requestAnimationFrame(updateCount);
        } else {
            element.style.transform = 'scale(1)';
            element.classList.add('highlight-blink');
            setTimeout(() => element.classList.remove('highlight-blink'), 2000);
        }
    }
    
    requestAnimationFrame(updateCount);
}

// Add item with predefined data
function addItemWithData(description = '', price = 0) {
    const template = document.getElementById('itemTemplate');
    const container = document.getElementById('itemsContainer');
    
    if (!template || !container) {
        console.error('Template or container not found!');
        return;
    }
    itemCount++;
    const clone = template.content.cloneNode(true);
    
    // Set unique IDs
    const card = clone.querySelector('.item-card');
    if (card) {
        card.setAttribute('data-item-id', itemCount);
    }
    
    // Set values if provided
    const descInput = clone.querySelector('.item-description');
    const qtyInput = clone.querySelector('.item-quantity');
    const priceInput = clone.querySelector('.item-price');
    
    if (descInput && description) {
        descInput.value = description;
    }
    if (qtyInput) {
        qtyInput.value = 1;
    }
    if (priceInput && price > 0) {
        priceInput.value = price;
    }
    
    // Append to container first
    container.appendChild(clone);
    
    // Now attach event listeners to the newly added card
    const addedCard = container.lastElementChild;
    if (addedCard) {
        // Add event listeners for calculation
        const inputs = addedCard.querySelectorAll('.item-quantity, .item-price');
        inputs.forEach(input => {
            input.addEventListener('input', calculateItemTotal);
            input.addEventListener('input', calculateTotals);
        });
        
        // Add remove button listener - FIXED
        const removeBtn = addedCard.querySelector('.remove-item-btn');
        if (removeBtn) {
            console.log('Attaching remove button listener');
            removeBtn.addEventListener('click', function(e) {
                e.preventDefault();
                e.stopPropagation();
                console.log('Remove button event triggered');
                removeItem(this);
            });
        } else {
            console.warn('Remove button not found in item card');
        }
        
        // Add fade-in animation
        setTimeout(() => {
            addedCard.classList.add('fade-in');
        }, 10);
    }
    
    calculateTotals();
    console.log('Item added:', itemCount);
}

// Show notification
function showNotification(message, type = 'info') {
    // Create notification element
    const notification = document.createElement('div');
    notification.className = `alert alert-${type} alert-dismissible fade show position-fixed`;
    notification.style.cssText = 'top: 20px; right: 20px; z-index: 9999; min-width: 300px;';
    notification.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;
    
    document.body.appendChild(notification);
    
    // Auto dismiss after 3 seconds
    setTimeout(() => {
        notification.remove();
    }, 3000);
}

// Initialize all event listeners
function initializeEventListeners() {
    // Add item button
    const addItemBtn = document.getElementById('addItemBtn');
    if (addItemBtn) {
        addItemBtn.addEventListener('click', () => addItemWithData());
        console.log('Add Item button listener attached');
    }

    // Form submission
    const invoiceForm = document.getElementById('invoiceForm');
    if (invoiceForm) {
        invoiceForm.addEventListener('submit', handleFormSubmit);
        console.log('Form submit listener attached');
    } else {
        console.error('Invoice form not found!');
    }

    // Tax and discount inputs
    const taxRateInput = document.getElementById('tax_rate');
    const discountInput = document.getElementById('discount_amount');
    
    if (taxRateInput) {
        taxRateInput.addEventListener('input', calculateTotals);
    }
    
    if (discountInput) {
        discountInput.addEventListener('input', calculateTotals);
    }
}

// Add new item row
function addItem() {
    const template = document.getElementById('itemTemplate');
    const container = document.getElementById('itemsContainer');
    
    if (!template || !container) return;
    
    // Clone template
    const clone = template.content.cloneNode(true);
    const itemCard = clone.querySelector('.item-card');
    
    // Set unique ID
    itemCount++;
    itemCard.setAttribute('data-item-id', itemCount);
    
    // Add animation
    itemCard.classList.add('fade-in');
    
    // Add event listeners to inputs
    const quantityInput = clone.querySelector('.item-quantity');
    const priceInput = clone.querySelector('.item-price');
    const removeBtn = clone.querySelector('.remove-item-btn');
    
    quantityInput.addEventListener('input', function() {
        updateItemAmount(itemCard);
        calculateTotals();
    });
    
    priceInput.addEventListener('input', function() {
        updateItemAmount(itemCard);
        calculateTotals();
    });
    
    removeBtn.addEventListener('click', function() {
        removeItem(itemCard);
    });
    
    // Append to container
    container.appendChild(clone);
    
    // Focus on description
    const descInput = itemCard.querySelector('.item-description');
    if (descInput) {
        descInput.focus();
    }
}

// Calculate individual item total
function calculateItemTotal(event) {
    const itemCard = event.target.closest('.item-card');
    if (!itemCard) return;
    
    const quantity = parseFloat(itemCard.querySelector('.item-quantity')?.value) || 0;
    const price = parseFloat(itemCard.querySelector('.item-price')?.value) || 0;
    const amount = quantity * price;
    
    const amountDisplay = itemCard.querySelector('.item-amount');
    if (amountDisplay) {
        amountDisplay.textContent = formatCurrency(amount);
    }
}

// Remove item - FIXED VERSION
function removeItem(button) {
    console.log('Remove button clicked');
    
    // Find the item card
    const itemCard = button.closest('.item-card');
    
    if (!itemCard) {
        console.error('Item card not found!');
        return;
    }
    
    console.log('Removing item card...');
    
    // Add fade-out animation
    itemCard.style.transition = 'all 0.3s ease';
    itemCard.style.opacity = '0';
    itemCard.style.transform = 'translateX(20px)';
    
    // Remove after animation
    setTimeout(() => {
        itemCard.remove();
        calculateTotals();
        console.log('Item removed successfully');
    }, 300);
}

// Calculate all totals
function calculateTotals() {
    const items = document.querySelectorAll('.item-card');
    let subtotal = 0;
    
    // Calculate subtotal from all items
    items.forEach(item => {
        const quantity = parseFloat(item.querySelector('.item-quantity').value) || 0;
        const price = parseFloat(item.querySelector('.item-price').value) || 0;
        subtotal += quantity * price;
    });
    
    // Get tax rate and discount
    const taxRate = parseFloat(document.getElementById('tax_rate')?.value) || 0;
    const discount = parseFloat(document.getElementById('discount_amount')?.value) || 0;
    
    // Calculate tax and total
    const taxAmount = (subtotal * taxRate) / 100;
    const total = subtotal + taxAmount - discount;
    
    // Update display
    updateFinancialDisplay(subtotal, taxAmount, discount, total);
}

// Update financial summary display with animations
function updateFinancialDisplay(subtotal, tax, discount, total) {
    const subtotalEl = document.getElementById('displaySubtotal');
    const taxEl = document.getElementById('displayTax');
    const discountEl = document.getElementById('displayDiscount');
    const totalEl = document.getElementById('displayTotal');
    
    if (subtotalEl) subtotalEl.textContent = formatCurrency(subtotal);
    if (taxEl) taxEl.textContent = formatCurrency(tax);
    if (discountEl) discountEl.textContent = '- ' + formatCurrency(discount);
    
    // Animate total with smooth counting effect
    if (totalEl) {
        animateCount(totalEl, total, 400);
        // Add pulse effect to total
        totalEl.style.animation = 'none';
        setTimeout(() => {
            totalEl.style.animation = 'pulseGlow 0.5s ease-out';
        }, 10);
    }
}

// Format currency (Indonesian Rupiah)
function formatCurrency(amount) {
    return 'Rp ' + Math.round(amount).toLocaleString('id-ID');
}

// Handle form submission
async function handleFormSubmit(e) {
    // CRITICAL: Prevent default form submission first!
    e.preventDefault();
    e.stopPropagation();
    
    console.log('Form submitted!');
    
    // Validate form
    if (!validateForm()) {
        console.log('Form validation failed');
        return false;
    }
    
    // Collect form data
    const formData = collectFormData();
    console.log('Form data collected:', formData);
    
    // Show loading state
    const submitBtn = e.target.querySelector('button[type="submit"]');
    if (!submitBtn) {
        console.error('Submit button not found!');
        return false;
    }
    
    const originalText = submitBtn.innerHTML;
    submitBtn.disabled = true;
    submitBtn.textContent = 'Menyimpan...';
    
    try {
        console.log('Sending request to server...');
        
        // Send to server
        const response = await fetch('/invoice/create', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(formData)
        });
        
        console.log('Response status:', response.status);
        console.log('Response ok:', response.ok);
        
        // Always parse response first
        const result = await response.json();
        console.log('Server response:', result);
        
        // Check if successful
        if (!response.ok || !result.success) {
            // Throw error with server message
            throw new Error(result.message || `Server error: ${response.status}`);
        }
        
        // Success!
        showNotification('Invoice berhasil dibuat.', 'success');
        
        // Redirect to preview after short delay
        setTimeout(() => {
            console.log('Redirecting to preview...');
            window.location.href = `/invoice/preview/${result.invoice_id}`;
        }, 1500);
        
    } catch (error) {
        console.error('=== ERROR SUBMITTING FORM ===');
        console.error('Error object:', error);
        
        let errorMessage = 'Terjadi kesalahan saat menyimpan invoice';
        
        // Try to extract error message from response
        try {
            if (error instanceof Response) {
                const errorData = await error.json();
                console.error('Server response:', errorData);
                errorMessage = errorData.message || errorMessage;
            }
        } catch (e) {
            console.error('Could not parse error response');
        }
        
        showNotification(errorMessage, 'danger');
        
        // Restore button
        submitBtn.disabled = false;
        submitBtn.innerHTML = originalText;
    }
    
    return false;
}

// Validate form
function validateForm() {
    const items = document.querySelectorAll('.item-card');
    
    if (items.length === 0) {
        showNotification('Tambahkan minimal satu item layanan', 'warning');
        return false;
    }
    
    // Check if all items have description and price
    for (let item of items) {
        const description = item.querySelector('.item-description').value.trim();
        const price = parseFloat(item.querySelector('.item-price').value) || 0;
        
        if (!description) {
            showNotification('Semua item harus memiliki deskripsi', 'warning');
            return false;
        }
        
        if (price <= 0) {
            showNotification('Harga item harus lebih dari 0', 'warning');
            return false;
        }
    }
    
    return true;
}

// Collect form data
function collectFormData() {
    const items = [];
    const itemCards = document.querySelectorAll('.item-card');
    
    // Collect items
    itemCards.forEach(card => {
        const description = card.querySelector('.item-description').value.trim();
        const quantity = parseInt(card.querySelector('.item-quantity').value) || 1;
        const unitPrice = parseFloat(card.querySelector('.item-price').value) || 0;
        const amount = quantity * unitPrice;
        
        items.push({
            description,
            quantity,
            unit_price: unitPrice,
            amount
        });
    });
    
    // Calculate totals
    const subtotal = items.reduce((sum, item) => sum + item.amount, 0);
    const taxRate = parseFloat(document.getElementById('tax_rate').value) || 0;
    const discountAmount = parseFloat(document.getElementById('discount_amount').value) || 0;
    
    // Prepare data object
    return {
        business_category: document.getElementById('business_category').value,
        invoice_date: document.getElementById('invoice_date').value,
        due_date: document.getElementById('due_date').value || null,
        client_name: document.getElementById('client_name').value.trim(),
        client_email: document.getElementById('client_email').value.trim() || null,
        client_phone: document.getElementById('client_phone').value.trim() || null,
        client_address: document.getElementById('client_address').value.trim() || null,
        subtotal: subtotal,
        tax_rate: taxRate,
        discount_amount: discountAmount,
        payment_status: document.getElementById('payment_status').value,
        payment_method: document.getElementById('payment_method').value || null,
        payment_notes: document.getElementById('payment_notes').value.trim() || null,
        items: items
    };
}



// Print invoice
function printInvoice() {
    window.print();
}

// Export functions for global access
window.addItem = addItem;
window.removeItem = removeItem;
window.calculateTotals = calculateTotals;
window.printInvoice = printInvoice;
