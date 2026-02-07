// Admin JavaScript

// Confirm action
function confirmAction(message) {
    return confirm(message || 'Are you sure?');
}

// Alert notifications
function showAlert(message, type = 'info') {
    const alert = document.createElement('div');
    alert.className = `alert alert-${type} alert-dismissible fade show`;
    alert.innerHTML = `
        ${message}
        <button type="button" class="btn-close" onclick="this.parentElement.remove()"></button>
    `;
    
    const content = document.querySelector('.admin-content');
    if (content) {
        content.insertBefore(alert, content.firstChild);
    }
    
    setTimeout(() => {
        alert.remove();
    }, 5000);
}

// Get element by ID
function getElement(id) {
    return document.getElementById(id);
}

// Highlight row on hover
document.querySelectorAll('.admin-table tbody tr').forEach(row => {
    row.addEventListener('mouseenter', function() {
        this.style.backgroundColor = '#f0f0f0';
    });
    row.addEventListener('mouseleave', function() {
        this.style.backgroundColor = '#ffffff';
    });
});

// Number formatting
function formatNumber(num) {
    return num.toFixed(2).replace(/\B(?=(\d{3})+(?!\d))/g, ',');
}

console.log('Admin panel loaded');
