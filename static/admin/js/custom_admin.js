// فایل: static/admin/js/custom_admin.js

document.addEventListener('DOMContentLoaded', function() {
    
    // اضافه کردن انیمیشن به دکمه‌ها
    const buttons = document.querySelectorAll('.button, input[type=submit], input[type=button], button');
    buttons.forEach(button => {
        button.addEventListener('click', function(e) {
            // ایجاد افکت ripple
            const ripple = document.createElement('span');
            const rect = this.getBoundingClientRect();
            const size = Math.max(rect.width, rect.height);
            const x = e.clientX - rect.left - size / 2;
            const y = e.clientY - rect.top - size / 2;
            
            ripple.style.width = ripple.style.height = size + 'px';
            ripple.style.left = x + 'px';
            ripple.style.top = y + 'px';
            ripple.classList.add('ripple');
            
            this.appendChild(ripple);
            
            setTimeout(() => {
                ripple.remove();
            }, 600);
        });
    });
    
    // بهبود جدول‌ها - اضافه کردن hover effect
    const tableRows = document.querySelectorAll('#result_list tbody tr');
    tableRows.forEach(row => {
        row.addEventListener('mouseenter', function() {
            this.style.transform = 'translateY(-2px)';
        });
        
        row.addEventListener('mouseleave', function() {
            this.style.transform = 'translateY(0)';
        });
    });
    
    // اضافه کردن loading state به فرم‌ها
    const forms = document.querySelectorAll('form');
    forms.forEach(form => {
        form.addEventListener('submit', function() {
            const submitButtons = this.querySelectorAll('input[type=submit], button[type=submit]');
            submitButtons.forEach(button => {
                button.classList.add('loading');
                button.disabled = true;
                button.value = 'در حال پردازش...';
            });
        });
    });
    
    // بهبود messages - auto hide
    const messages = document.querySelectorAll('.messagelist li');
    messages.forEach((message, index) => {
        // اضافه کردن دکمه بستن
        const closeBtn = document.createElement('button');
        closeBtn.innerHTML = '×';
        closeBtn.style.cssText = `
            position: absolute;
            right: 10px;
            top: 50%;
            transform: translateY(-50%);
            background: none;
            border: none;
            font-size: 20px;
            cursor: pointer;
            color: inherit;
            opacity: 0.7;
            transition: opacity 0.3s ease;
        `;
        
        closeBtn.addEventListener('click', function() {
            message.style.animation = 'fadeOut 0.3s ease-out forwards';
            setTimeout(() => message.remove(), 300);
        });
        
        closeBtn.addEventListener('mouseenter', function() {
            this.style.opacity = '1';
        });
        
        closeBtn.addEventListener('mouseleave', function() {
            this.style.opacity = '0.7';
        });
        
        message.appendChild(closeBtn);
        
        // Auto hide success messages after 5 seconds
        if (message.classList.contains('success')) {
            setTimeout(() => {
                if (message.parentNode) {
                    message.style.animation = 'fadeOut 0.3s ease-out forwards';
                    setTimeout(() => message.remove(), 300);
                }
            }, 5000);
        }
    });
    
    // بهبود search box
    const searchInput = document.querySelector('#changelist-search input[type="text"]');
    if (searchInput) {
        // اضافه کردن placeholder متحرک
        const placeholder = searchInput.getAttribute('placeholder') || 'جستجو...';
        let placeholderIndex = 0;
        let isDeleting = false;
        
        function animatePlaceholder() {
            if (!document.activeElement === searchInput) {
                const currentPlaceholder = placeholder.substring(0, placeholderIndex);
                searchInput.setAttribute('placeholder', currentPlaceholder + '|');
                
                if (!isDeleting && placeholderIndex < placeholder.length) {
                    placeholderIndex++;
                } else if (!isDeleting && placeholderIndex === placeholder.length) {
                    setTimeout(() => isDeleting = true, 2000);
                } else if (isDeleting && placeholderIndex > 0) {
                    placeholderIndex--;
                } else if (isDeleting && placeholderIndex === 0) {
                    isDeleting = false;
                }
            }
        }
        
        // setInterval(animatePlaceholder, 100);
        
        // اضافه کردن search suggestions (اگر نیاز باشد)
        searchInput.addEventListener('input', function() {
            // می‌توانید اینجا منطق پیشنهاد جستجو اضافه کنید
        });
    }
    
    // بهبود filter sidebar
    const filterLinks = document.querySelectorAll('#changelist-filter a');
    filterLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            // اضافه کردن loading state
            this.style.opacity = '0.6';
            this.innerHTML += ' <span class="loading-spinner">⟳</span>';
        });
    });
    
    // اضافه کردن keyboard shortcuts
    document.addEventListener('keydown', function(e) {
        // Ctrl + S برای ذخیره
        if (e.ctrlKey && e.key === 's') {
            e.preventDefault();
            const saveButton = document.querySelector('input[name="_save"], button[name="_save"]');
            if (saveButton) {
                saveButton.click();
            }
        }
        
        // Escape برای بستن modal ها
        if (e.key === 'Escape') {
            const modals = document.querySelectorAll('.modal, .popup');
            modals.forEach(modal => {
                if (modal.style.display !== 'none') {
                    modal.style.display = 'none';
                }
            });
        }
    });
    
    // بهبود responsive tables
    function makeTablesResponsive() {
        const tables = document.querySelectorAll('#result_list');
        tables.forEach(table => {
            if (window.innerWidth < 768) {
                table.style.fontSize = '12px';
                const cells = table.querySelectorAll('td, th');
                cells.forEach(cell => {
                    cell.style.padding = '8px 4px';
                });
            }
        });
    }
    
    window.addEventListener('resize', makeTablesResponsive);
    makeTablesResponsive();
    
    // اضافه کردن smooth scrolling
    const links = document.querySelectorAll('a[href^="#"]');
    links.forEach(link => {
        link.addEventListener('click', function(e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });
    
    // بهبود form validation
    const requiredFields = document.querySelectorAll('input[required], select[required], textarea[required]');
    requiredFields.forEach(field => {
        field.addEventListener('invalid', function() {
            this.style.borderColor = '#dc3545';
            this.style.boxShadow = '0 0 0 3px rgba(220, 53, 69, 0.1)';
        });
        
        field.addEventListener('input', function() {
            if (this.validity.valid) {
                this.style.borderColor = '#28a745';
                this.style.boxShadow = '0 0 0 3px rgba(40, 167, 69, 0.1)';
            }
        });
    });
    
});

// اضافه کردن CSS برای انیمیشن‌ها
const style = document.createElement('style');
style.textContent = `
    .ripple {
        position: absolute;
        border-radius: 50%;
        background: rgba(255, 255, 255, 0.3);
        transform: scale(0);
        animation: ripple-animation 0.6s linear;
        pointer-events: none;
    }
    
    @keyframes ripple-animation {
        to {
            transform: scale(4);
            opacity: 0;
        }
    }
    
    @keyframes fadeOut {
        from { opacity: 1; transform: translateY(0); }
        to { opacity: 0; transform: translateY(-10px); }
    }
    
    .loading-spinner {
        animation: spin 1s linear infinite;
        display: inline-block;
    }
`;
document.head.appendChild(style);
