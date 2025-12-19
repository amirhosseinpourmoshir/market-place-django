// فایل: static/admin/js/custom_jazzmin.js

document.addEventListener('DOMContentLoaded', function() {
    
    // اضافه کردن پارتیکل‌های متحرک به پس‌زمینه
    createFloatingParticles();


    // const headTag = document.querySelector('head');
    // const stylesheet = document.createElement('link');
    // stylesheet.setAttribute('href' , 'http://127.0.0.1:8000/static/css/fontawesome.css');
    // headTag.appendChild(stylesheet);

    
    // اضافه کردن انیمیشن به کارت‌ها
    const cards = document.querySelectorAll('.card, .small-box');
    cards.forEach((card, index) => {
        card.style.animationDelay = `${index * 0.15}s`;
        card.classList.add('glass-morphism', 'hover-lift');
        
        // اضافه کردن efect موس
        card.addEventListener('mouseenter', function() {
            this.style.transform = 'translateY(-10px) scale(1.02)';
            this.style.boxShadow = '0 25px 50px rgba(0,0,0,0.3)';
        });
        
        card.addEventListener('mouseleave', function() {
            this.style.transform = 'translateY(0) scale(1)';
            this.style.boxShadow = '0 8px 32px 0 rgba(31, 38, 135, 0.37)';
        });
    });
    
    // بهبود دکمه‌ها با ripple effect پیشرفته
    const buttons = document.querySelectorAll('.btn');
    buttons.forEach(button => {
        button.addEventListener('click', function(e) {
            // حذف ripple قبلی
            const existingRipple = this.querySelector('.ripple');
            if (existingRipple) {
                existingRipple.remove();
            }
            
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
            
            // انیمیشن پالس برای دکمه
            this.style.transform = 'scale(0.95)';
            setTimeout(() => {
                this.style.transform = 'scale(1)';
            }, 150);
            
            setTimeout(() => {
                if (ripple.parentNode) {
                    ripple.remove();
                }
            }, 800);
        });
        
        // اضافه کردن hover effect
        button.addEventListener('mouseenter', function() {
            this.style.transform = 'translateY(-3px)';
            this.style.boxShadow = '0 15px 35px rgba(0,0,0,0.3)';
        });
        
        button.addEventListener('mouseleave', function() {
            this.style.transform = 'translateY(0)';
        });
    });
    
    // بهبود جدول‌ها با انیمیشن‌های پیشرفته
    const tableRows = document.querySelectorAll('.table tbody tr');
    tableRows.forEach((row, index) => {
        row.style.animationDelay = `${index * 0.05}s`;
        row.classList.add('animate-fadeInUp');
        
        row.addEventListener('mouseenter', function() {
            this.style.transform = 'scale(1.02) translateX(10px)';
            this.style.background = 'rgba(255,255,255,0.15)';
            this.style.boxShadow = '0 10px 25px rgba(0,0,0,0.2)';
            this.style.zIndex = '10';
        });
        
        row.addEventListener('mouseleave', function() {
            this.style.transform = 'scale(1) translateX(0)';
            this.style.background = 'rgba(255,255,255,0.05)';
            this.style.boxShadow = 'none';
            this.style.zIndex = '1';
        });
    });
    
    // اضافه کردن loading state پیشرفته به فرم‌ها
    const forms = document.querySelectorAll('form');
    forms.forEach(form => {
        form.addEventListener('submit', function() {
            showLoadingOverlay();
            
            const submitButtons = this.querySelectorAll('button[type=submit], input[type=submit]');
            submitButtons.forEach(button => {
                button.classList.add('loading');
                button.disabled = true;
                
                if (button.tagName === 'BUTTON') {
                    const originalText = button.innerHTML;
                    button.innerHTML = '<i class="fas fa-spinner fa-spin"></i> در حال پردازش...';
                    button.dataset.originalText = originalText;
                } else {
                    button.dataset.originalValue = button.value;
                    button.value = 'در حال پردازش...';
                }
                
                // انیمیشن پالس
                button.classList.add('animate-pulse');
            });
        });
    });
    
    // بهبود sidebar navigation با انیمیشن‌های زیبا
    const sidebarLinks = document.querySelectorAll('.nav-sidebar .nav-link');
    sidebarLinks.forEach((link, index) => {
        link.style.animationDelay = `${index * 0.1}s`;
        
        link.addEventListener('click', function(e) {
            // حذف active از همه لینک‌ها
            sidebarLinks.forEach(l => {
                l.classList.remove('active');
                l.style.transform = 'translateX(0)';
            });
            
            // اضافه کردن active به لینک کلیک شده
            this.classList.add('active');
            this.style.transform = 'translateX(10px) scale(1.05)';
            
            // انیمیشن کلیک
            this.style.animation = 'bounce 0.6s ease';
            setTimeout(() => {
                this.style.animation = '';
            }, 600);
        });
        
        // Hover effects
        link.addEventListener('mouseenter', function() {
            if (!this.classList.contains('active')) {
                this.style.transform = 'translateX(8px)';
            }
            
            const icon = this.querySelector('.nav-icon');
            if (icon) {
                icon.style.transform = 'rotate(360deg) scale(1.2)';
            }
        });
        
        link.addEventListener('mouseleave', function() {
            if (!this.classList.contains('active')) {
                this.style.transform = 'translateX(0)';
            }
            
            const icon = this.querySelector('.nav-icon');
            if (icon) {
                icon.style.transform = 'rotate(0deg) scale(1)';
            }
        });
    });
    
    // Auto-hide alerts با انیمیشن‌های زیبا
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach((alert, index) => {
        alert.style.animationDelay = `${index * 0.2}s`;
        alert.classList.add('animate-fadeInUp');
        
        // اضافه کردن دکمه بستن زیبا
        if (!alert.querySelector('.close')) {
            const closeBtn = document.createElement('button');
            closeBtn.innerHTML = '✕';
            closeBtn.className = 'close';
            closeBtn.style.cssText = `
                position: absolute;
                right: 20px;
                top: 50%;
                transform: translateY(-50%);
                background: rgba(255,255,255,0.2);
                border: none;
                width: 30px;
                height: 30px;
                border-radius: 50%;
                font-size: 16px;
                cursor: pointer;
                color: inherit;
                transition: all 0.3s ease;
                display: flex;
                align-items: center;
                justify-content: center;
                backdrop-filter: blur(10px);
            `;
            
            closeBtn.addEventListener('mouseenter', function() {
                this.style.background = 'rgba(255,255,255,0.3)';
                this.style.transform = 'translateY(-50%) scale(1.1)';
            });
            
            closeBtn.addEventListener('mouseleave', function() {
                this.style.background = 'rgba(255,255,255,0.2)';
                this.style.transform = 'translateY(-50%) scale(1)';
            });
            
            closeBtn.addEventListener('click', function() {
                alert.style.animation = 'fadeOutUp 0.5s ease-out forwards';
                setTimeout(() => {
                    if (alert.parentNode) {
                        alert.remove();
                    }
                }, 500);
            });
            
            alert.style.position = 'relative';
            alert.appendChild(closeBtn);
        }
        
        // Auto hide success alerts
        if (alert.classList.contains('alert-success')) {
            setTimeout(() => {
                if (alert.parentNode) {
                    alert.style.animation = 'fadeOutUp 0.5s ease-out forwards';
                    setTimeout(() => {
                        if (alert.parentNode) {
                            alert.remove();
                        }
                    }, 500);
                }
            }, 6000);
        }
    });
    
    // بهبود search functionality
    const searchInputs = document.querySelectorAll('input[type="search"], input[name="q"]');
    searchInputs.forEach(input => {
        // اضافه کردن آیکون جستجو
        const parent = input.parentElement;
        if (!parent.querySelector('.search-icon')) {
            const icon = document.createElement('i');
            icon.className = 'fas fa-search search-icon';
            icon.style.cssText = `
                position: absolute;
                left: 15px;
                top: 50%;
                transform: translateY(-50%);
                color: rgba(255,255,255,0.7);
                pointer-events: none;
                transition: all 0.3s ease;
            `;
            parent.style.position = 'relative';
            parent.appendChild(icon);
        }
        
        input.addEventListener('focus', function() {
            this.parentElement.style.transform = 'scale(1.05)';
            const icon = this.parentElement.querySelector('.search-icon');
            if (icon) {
                icon.style.color = '#4facfe';
                icon.style.transform = 'translateY(-50%) scale(1.2)';
            }
        });
        
        input.addEventListener('blur', function() {
            this.parentElement.style.transform = 'scale(1)';
            const icon = this.parentElement.querySelector('.search-icon');
            if (icon) {
                icon.style.color = 'rgba(255,255,255,0.7)';
                icon.style.transform = 'translateY(-50%) scale(1)';
            }
        });
        
        // Live search animation
        input.addEventListener('input', function() {
            const icon = this.parentElement.querySelector('.search-icon');
            if (icon) {
                icon.style.animation = 'pulse 0.5s ease';
                setTimeout(() => {
                    icon.style.animation = '';
                }, 500);
            }
        });
    });
    
    // Smooth scrolling برای anchor links
    const anchorLinks = document.querySelectorAll('a[href^="#"]');
    anchorLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
                
                // انیمیشن highlight برای target
                target.style.animation = 'glow 2s ease-in-out';
                setTimeout(() => {
                    target.style.animation = '';
                }, 2000);
            }
        });
    });
    
    // بهبود tooltips با انیمیشن
    const elementsWithTitle = document.querySelectorAll('[title]');
    elementsWithTitle.forEach(element => {
        element.addEventListener('mouseenter', function(e) {
            const tooltip = document.createElement('div');
            tooltip.className = 'custom-tooltip glass-morphism';
            tooltip.textContent = this.getAttribute('title');
            tooltip.style.cssText = `
                position: absolute;
                background: rgba(0,0,0,0.8);
                backdrop-filter: blur(20px);
                color: white;
                padding: 12px 16px;
                border-radius: 12px;
                font-size: 13px;
                font-weight: 600;
                z-index: 10000;
                pointer-events: none;
                opacity: 0;
                transform: translateY(10px);
                transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
                box-shadow: 0 10px 30px rgba(0,0,0,0.3);
                border: 1px solid rgba(255,255,255,0.1);
                max-width: 200px;
                word-wrap: break-word;
            `;
            
            document.body.appendChild(tooltip);
            
            const rect = this.getBoundingClientRect();
            const tooltipRect = tooltip.getBoundingClientRect();
            
            let left = rect.left + (rect.width / 2) - (tooltipRect.width / 2);
            let top = rect.top - tooltipRect.height - 15;
            
            // بررسی مرزهای صفحه
            if (left < 10) left = 10;
            if (left + tooltipRect.width > window.innerWidth - 10) {
                left = window.innerWidth - tooltipRect.width - 10;
            }
            if (top < 10) {
                top = rect.bottom + 15;
            }
            
            tooltip.style.left = left + 'px';
            tooltip.style.top = top + 'px';
            
            // انیمیشن ظاهر شدن
            setTimeout(() => {
                tooltip.style.opacity = '1';
                tooltip.style.transform = 'translateY(0)';
            }, 10);
            
            this.addEventListener('mouseleave', function() {
                tooltip.style.opacity = '0';
                tooltip.style.transform = 'translateY(10px)';
                setTimeout(() => {
                    if (tooltip.parentNode) {
                        tooltip.remove();
                    }
                }, 300);
            }, { once: true });
        });
    });
    
    // Keyboard shortcuts پیشرفته
    document.addEventListener('keydown', function(e) {
        // Ctrl + S for save
        if (e.ctrlKey && e.key === 's') {
            e.preventDefault();
            const saveButton = document.querySelector('button[name="_save"], input[name="_save"]');
            if (saveButton) {
                saveButton.click();
                showNotification('فرم ذخیره شد', 'success');
            }
        }
        
        // Escape to close modals
        if (e.key === 'Escape') {
            const modals = document.querySelectorAll('.modal.show');
            modals.forEach(modal => {
                const closeButton = modal.querySelector('.btn-close, .close');
                if (closeButton) {
                    closeButton.click();
                }
            });
            
            // بستن tooltips
            const tooltips = document.querySelectorAll('.custom-tooltip');
            tooltips.forEach(tooltip => tooltip.remove());
        }
        
        // Alt + N for new record
        if (e.altKey && e.key === 'n') {
            e.preventDefault();
            const addButton = document.querySelector('a[href*="add/"]');
            if (addButton) {
                addButton.click();
                showNotification('رفتن به صفحه افزودن', 'info');
            }
        }
        
        // Ctrl + F for search
        if (e.ctrlKey && e.key === 'f') {
            e.preventDefault();
            const searchInput = document.querySelector('input[type="search"], input[name="q"]');
            if (searchInput) {
                searchInput.focus();
                searchInput.select();
            }
        }
        
        // Alt + H for home
        if (e.altKey && e.key === 'h') {
            e.preventDefault();
            window.location.href = '/admin/';
        }
    });
    
    // بهبود form validation با انیمیشن
    const requiredFields = document.querySelectorAll('input[required], select[required], textarea[required]');
    requiredFields.forEach(field => {
        field.addEventListener('invalid', function(e) {
            e.preventDefault();
            
            this.style.borderColor = '#ff416c';
            this.style.boxShadow = '0 0 0 4px rgba(255, 65, 108, 0.2)';
            this.style.animation = 'shake 0.5s ease-in-out';
            
            // اضافه کردن پیام خطا با انیمیشن
            let errorMsg = this.parentElement.querySelector('.error-message');
            if (!errorMsg) {
                errorMsg = document.createElement('div');
                errorMsg.className = 'error-message';
                errorMsg.style.cssText = `
                    color: #ff416c;
                    font-size: 12px;
                    margin-top: 8px;
                    font-weight: 600;
                    opacity: 0;
                    transform: translateY(-10px);
                    transition: all 0.3s ease;
                    background: rgba(255, 65, 108, 0.1);
                    padding: 8px 12px;
                    border-radius: 8px;
                    border: 1px solid rgba(255, 65, 108, 0.3);
                    backdrop-filter: blur(10px);
                `;
                this.parentElement.appendChild(errorMsg);
            }
            
            errorMsg.textContent = this.validationMessage || 'این فیلد الزامی است';
            
            setTimeout(() => {
                errorMsg.style.opacity = '1';
                errorMsg.style.transform = 'translateY(0)';
            }, 10);
            
            setTimeout(() => {
                this.style.animation = '';
            }, 500);
        });
        
        field.addEventListener('input', function() {
            if (this.validity.valid) {
                this.style.borderColor = '#11998e';
                this.style.boxShadow = '0 0 0 4px rgba(17, 153, 142, 0.2)';
                
                const errorMsg = this.parentElement.querySelector('.error-message');
                if (errorMsg) {
                    errorMsg.style.opacity = '0';
                    errorMsg.style.transform = 'translateY(-10px)';
                    setTimeout(() => {
                        if (errorMsg.parentNode) {
                            errorMsg.remove();
                        }
                    }, 300);
                }
                
                // انیمیشن موفقیت
                this.style.animation = 'pulse 0.3s ease';
                setTimeout(() => {
                    this.style.animation = '';
                }, 300);
            }
        });
        
        // Real-time validation
        field.addEventListener('blur', function() {
            if (this.value.trim() === '' && this.hasAttribute('required')) {
                this.dispatchEvent(new Event('invalid'));
            }
        });
    });
    
    // بهبود responsive tables
    function makeTablesResponsive() {
        const tables = document.querySelectorAll('.table');
        tables.forEach(table => {
            if (!table.parentElement.classList.contains('table-responsive')) {
                const wrapper = document.createElement('div');
                wrapper.className = 'table-responsive glass-morphism';
                wrapper.style.cssText = `
                    border-radius: 20px;
                    overflow: hidden;
                    margin-bottom: 30px;
                    box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.37);
                `;
                table.parentNode.insertBefore(wrapper, table);
                wrapper.appendChild(table);
                
                // اضافه کردن scroll indicator
                const scrollIndicator = document.createElement('div');
                scrollIndicator.style.cssText = `
                    position: absolute;
                    bottom: 0;
                    left: 0;
                    height: 3px;
                    background: linear-gradient(90deg, #667eea, #764ba2);
                    transition: width 0.3s ease;
                    border-radius: 0 0 20px 20px;
                `;
                wrapper.style.position = 'relative';
                wrapper.appendChild(scrollIndicator);
                
                wrapper.addEventListener('scroll', function() {
                    const scrollPercent = (this.scrollLeft / (this.scrollWidth - this.clientWidth)) * 100;
                    scrollIndicator.style.width = scrollPercent + '%';
                });
            }
        });
    }
    
    makeTablesResponsive();
    
    // Auto-refresh for real-time data
    const autoRefreshElements = document.querySelectorAll('[data-auto-refresh]');
    autoRefreshElements.forEach(element => {
        const interval = parseInt(element.getAttribute('data-auto-refresh')) || 30000;
        
        setInterval(() => {
            // اضافه کردن loading indicator
            const loadingIndicator = document.createElement('div');
            loadingIndicator.style.cssText = `
                position: absolute;
                top: 10px;
                right: 10px;
                width: 20px;
                height: 20px;
                border: 2px solid rgba(255,255,255,0.3);
                border-top: 2px solid #4facfe;
                border-radius: 50%;
                animation: spin 1s linear infinite;
                z-index: 1000;
            `;
            
            element.style.position = 'relative';
            element.appendChild(loadingIndicator);
            
            // شبیه‌سازی refresh
            setTimeout(() => {
                loadingIndicator.remove();
                showNotification('داده‌ها بروزرسانی شد', 'success');
            }, 2000);
            
            console.log('Auto refreshing element:', element);
        }, interval);
    });
    
    // Theme switcher پیشرفته
    function createThemeSwitcher() {
        const switcher = document.createElement('div');
        switcher.innerHTML = `
            <button class="btn btn-sm theme-switcher glass-morphism" 
                    style="position: fixed; bottom: 30px; right: 30px; z-index: 1000; 
                           border-radius: 50%; width: 60px; height: 60px; border: none;
                           transition: all 0.3s ease; box-shadow: 0 8px 32px rgba(31, 38, 135, 0.37);">
                <i class="fas fa-palette" style="font-size: 20px; color: white;"></i>
            </button>
        `;
        
        document.body.appendChild(switcher);
        
        const button = switcher.querySelector('.theme-switcher');
        
        button.addEventListener('mouseenter', function() {
            this.style.transform = 'scale(1.1) rotate(10deg)';
            this.style.boxShadow = '0 15px 40px rgba(31, 38, 135, 0.5)';
        });
        
        button.addEventListener('mouseleave', function() {
            this.style.transform = 'scale(1) rotate(0deg)';
            this.style.boxShadow = '0 8px 32px rgba(31, 38, 135, 0.37)';
        });
        
        button.addEventListener('click', function() {
            document.body.classList.toggle('dark-theme');
            const isDark = document.body.classList.contains('dark-theme');
            
            localStorage.setItem('darkTheme', isDark);
            
            // انیمیشن تغییر تم
            this.style.animation = 'spin 0.5s ease';
            setTimeout(() => {
                this.style.animation = '';
            }, 500);
            
            showNotification(isDark ? 'تم تیره فعال شد' : 'تم روشن فعال شد', 'info');
        });
        
        // بارگذاری تنظیمات ذخیره شده
        if (localStorage.getItem('darkTheme') === 'true') {
            document.body.classList.add('dark-theme');
        }
    }
    
    createThemeSwitcher();
    
    // Performance monitoring
    function logPerformance() {
        if (window.performance) {
            const loadTime = window.performance.timing.loadEventEnd - window.performance.timing.navigationStart;
            console.log(`🚀 صفحه در ${loadTime}ms بارگذاری شد`);
            
            if (loadTime > 3000) {
                showNotification('بارگذاری صفحه کند بود', 'warning');
            }
        }
    }
    
    window.addEventListener('load', logPerformance);
    
    // بهبود تعامل با زیردستان
    const subordinateItems = document.querySelectorAll('.subordinate-item');
    subordinateItems.forEach((item, index) => {
        item.style.animationDelay = `${index * 0.1}s`;
        item.classList.add('animate-fadeInUp');
        
        // اضافه کردن hover effects
        item.addEventListener('mouseenter', function() {
            this.style.transform = 'translateX(10px) scale(1.02)';
            this.style.background = 'rgba(255,255,255,0.15)';
            
            const avatar = this.querySelector('.subordinate-avatar');
            if (avatar) {
                avatar.style.transform = 'scale(1.15) rotate(5deg)';
            }
        });
        
        item.addEventListener('mouseleave', function() {
            this.style.transform = 'translateX(0) scale(1)';
            this.style.background = 'transparent';
            
            const avatar = this.querySelector('.subordinate-avatar');
            if (avatar) {
                avatar.style.transform = 'scale(1) rotate(0deg)';
            }
        });
    });
    
    // بهبود tooltip برای تعداد زیردستان
    const subordinateCounts = document.querySelectorAll('.subordinates-count');
    subordinateCounts.forEach(count => {
        count.addEventListener('mouseenter', function() {
            this.style.transform = 'scale(1.2) rotate(5deg)';
            this.style.boxShadow = '0 10px 25px rgba(102, 126, 234, 0.5)';
        });
        
        count.addEventListener('mouseleave', function() {
            this.style.transform = 'scale(1) rotate(0deg)';
            this.style.boxShadow = '0 5px 15px rgba(102, 126, 234, 0.3)';
        });
    });
    
    // اضافه کردن confirm برای عملیات حساس
    const actionSelect = document.querySelector('select[name="action"]');
    if (actionSelect) {
        actionSelect.addEventListener('change', function() {
            const selectedAction = this.value;
            if (selectedAction.includes('reset') || selectedAction.includes('delete')) {
                const form = this.closest('form');
                
                form.addEventListener('submit', function(e) {
                    e.preventDefault();
                    
                    showConfirmDialog(
                        'تأیید عملیات',
                        'آیا از انجام این عملیات اطمینان دارید؟ این عمل قابل بازگشت نیست.',
                        () => {
                            // تأیید شد
                            form.removeEventListener('submit', arguments.callee);
                            form.submit();
                        },
                        () => {
                            // لغو شد
                            showNotification('عملیات لغو شد', 'info');
                        }
                    );
                });
            }
        });
    }
    
    // بهبود responsive design
    function adjustForMobile() {
        const isMobile = window.innerWidth < 768;
        
        if (isMobile) {
            // تنظیمات موبایل
            const subordinateItems = document.querySelectorAll('.subordinate-item');
            subordinateItems.forEach(item => {
                item.style.flexDirection = 'column';
                item.style.alignItems = 'flex-start';
                item.style.padding = '15px';
            });
            
            // کاهش انیمیشن‌ها در موبایل
            const cards = document.querySelectorAll('.card, .small-box');
            cards.forEach(card => {
                card.style.transition = 'all 0.2s ease';
            });
            
            // حذف پارتیکل‌ها در موبایل
            const particles = document.querySelector('.floating-particles');
            if (particles) {
                particles.style.display = 'none';
            }
        } else {
            // تنظیمات دسکتاپ
            const particles = document.querySelector('.floating-particles');
            if (particles) {
                particles.style.display = 'block';
            }
        }
    }
    
    window.addEventListener('resize', debounce(adjustForMobile, 250));
    adjustForMobile();
    
    // اضافه کردن intersection observer برای انیمیشن‌های lazy
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };
    
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('animate-fadeInUp');
                observer.unobserve(entry.target);
            }
        });
    }, observerOptions);
    
    // مشاهده عناصر برای انیمیشن lazy
    const elementsToAnimate = document.querySelectorAll('.card:not(.animated), .small-box:not(.animated)');
    elementsToAnimate.forEach(el => {
        observer.observe(el);
    });
});

// توابع کمکی

// تابع ایجاد پارتیکل‌های شناور
function createFloatingParticles() {
    const particlesContainer = document.createElement('div');
    particlesContainer.className = 'floating-particles';
    particlesContainer.style.cssText = `
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        pointer-events: none;
        z-index: -1;
        overflow: hidden;
    `;
    
    document.body.appendChild(particlesContainer);
    
    // ایجاد پارتیکل‌ها
    for (let i = 0; i < 50; i++) {
        const particle = document.createElement('div');
        particle.style.cssText = `
            position: absolute;
            width: ${Math.random() * 6 + 2}px;
            height: ${Math.random() * 6 + 2}px;
            background: rgba(255, 255, 255, ${Math.random() * 0.3 + 0.1});
            border-radius: 50%;
            left: ${Math.random() * 100}%;
            top: ${Math.random() * 100}%;
            animation: floatParticle ${Math.random() * 20 + 10}s linear infinite;
            animation-delay: ${Math.random() * 5}s;
        `;
        
        particlesContainer.appendChild(particle);
    }
}

// تابع نمایش loading overlay
function showLoadingOverlay() {
    const overlay = document.createElement('div');
    overlay.className = 'loading-overlay';
    overlay.innerHTML = `
        <div class="loading-content glass-morphism" style="padding: 40px; border-radius: 20px; text-align: center;">
            <div class="loading-spinner" style="margin: 0 auto 20px;"></div>
            <h4 style="color: white; margin: 0; font-weight: 600;">در حال پردازش...</h4>
            <p style="color: rgba(255,255,255,0.8); margin: 10px 0 0 0;">لطفاً صبر کنید</p>
        </div>
    `;
    
    overlay.style.cssText = `
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: rgba(0,0,0,0.5);
        backdrop-filter: blur(10px);
        display: flex;
        justify-content: center;
        align-items: center;
        z-index: 10000;
        opacity: 0;
        transition: opacity 0.3s ease;
    `;
    
    document.body.appendChild(overlay);
    
    setTimeout(() => {
        overlay.style.opacity = '1';
    }, 10);
    
    // حذف خودکار بعد از 10 ثانیه
    setTimeout(() => {
        if (overlay.parentNode) {
            overlay.style.opacity = '0';
            setTimeout(() => {
                if (overlay.parentNode) {
                    overlay.remove();
                }
            }, 300);
        }
    }, 10000);
    
    return overlay;
}

// تابع نمایش notification
function showNotification(message, type = 'info', duration = 4000) {
    const notification = document.createElement('div');
    notification.className = `notification notification-${type} glass-morphism`;
    
    const icons = {
        success: '✅',
        error: '❌',
        warning: '⚠️',
        info: 'ℹ️'
    };
    
    const colors = {
        success: 'rgba(17, 153, 142, 0.9)',
        error: 'rgba(255, 65, 108, 0.9)',
        warning: 'rgba(240, 147, 251, 0.9)',
        info: 'rgba(79, 172, 254, 0.9)'
    };
    
    notification.innerHTML = `
        <div style="display: flex; align-items: center; gap: 12px;">
            <span style="font-size: 20px;">${icons[type]}</span>
            <span style="font-weight: 600; color: white;">${message}</span>
        </div>
    `;
    
    notification.style.cssText = `
        position: fixed;
        top: 30px;
        right: 30px;
        background: ${colors[type]};
        backdrop-filter: blur(20px);
        border: 1px solid rgba(255,255,255,0.2);
        border-radius: 15px;
        padding: 16px 20px;
        z-index: 10001;
        transform: translateX(400px);
        transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
        box-shadow: 0 10px 30px rgba(0,0,0,0.3);
        max-width: 350px;
        cursor: pointer;
    `;
    
    document.body.appendChild(notification);
    
    setTimeout(() => {
        notification.style.transform = 'translateX(0)';
    }, 10);
    
    // کلیک برای بستن
    notification.addEventListener('click', function() {
        this.style.transform = 'translateX(400px)';
        setTimeout(() => {
            if (this.parentNode) {
                this.remove();
            }
        }, 400);
    });
    
    // بستن خودکار
    setTimeout(() => {
        if (notification.parentNode) {
            notification.style.transform = 'translateX(400px)';
            setTimeout(() => {
                if (notification.parentNode) {
                    notification.remove();
                }
            }, 400);
        }
    }, duration);
}

// تابع نمایش dialog تأیید
function showConfirmDialog(title, message, onConfirm, onCancel) {
    const dialog = document.createElement('div');
    dialog.className = 'confirm-dialog';
    dialog.innerHTML = `
        <div class="confirm-dialog-backdrop" style="
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: rgba(0,0,0,0.5);
            backdrop-filter: blur(10px);
            z-index: 10002;
            display: flex;
            justify-content: center;
            align-items: center;
            opacity: 0;
            transition: opacity 0.3s ease;
        ">
            <div class="confirm-dialog-content glass-morphism" style="
                background: rgba(255,255,255,0.1);
                backdrop-filter: blur(20px);
                border: 1px solid rgba(255,255,255,0.2);
                border-radius: 20px;
                padding: 30px;
                max-width: 400px;
                width: 90%;
                text-align: center;
                transform: scale(0.8);
                transition: transform 0.3s ease;
            ">
                <h3 style="color: white; margin: 0 0 15px 0; font-weight: 700;">${title}</h3>
                <p style="color: rgba(255,255,255,0.9); margin: 0 0 25px 0; line-height: 1.6;">${message}</p>
                <div style="display: flex; gap: 15px; justify-content: center;">
                    <button class="btn-confirm" style="
                        background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%);
                        color: white;
                        border: none;
                        padding: 12px 25px;
                        border-radius: 12px;
                        font-weight: 600;
                        cursor: pointer;
                        transition: all 0.3s ease;
                    ">تأیید</button>
                    <button class="btn-cancel" style="
                        background: linear-gradient(135deg, #ff416c 0%, #ff4b2b 100%);
                        color: white;
                        border: none;
                        padding: 12px 25px;
                        border-radius: 12px;
                        font-weight: 600;
                        cursor: pointer;
                        transition: all 0.3s ease;
                    ">لغو</button>
                </div>
            </div>
        </div>
    `;
    
    document.body.appendChild(dialog);
    
    const backdrop = dialog.querySelector('.confirm-dialog-backdrop');
    const content = dialog.querySelector('.confirm-dialog-content');
    const confirmBtn = dialog.querySelector('.btn-confirm');
    const cancelBtn = dialog.querySelector('.btn-cancel');
    
    // انیمیشن ظاهر شدن
    setTimeout(() => {
        backdrop.style.opacity = '1';
        content.style.transform = 'scale(1)';
    }, 10);
    
    // رویدادها
    confirmBtn.addEventListener('click', function() {
        closeDialog();
        if (onConfirm) onConfirm();
    });
    
    cancelBtn.addEventListener('click', function() {
        closeDialog();
        if (onCancel) onCancel();
    });
    
    backdrop.addEventListener('click', function(e) {
        if (e.target === backdrop) {
            closeDialog();
            if (onCancel) onCancel();
        }
    });
    
    function closeDialog() {
        backdrop.style.opacity = '0';
        content.style.transform = 'scale(0.8)';
        setTimeout(() => {
            if (dialog.parentNode) {
                dialog.remove();
            }
        }, 300);
    }
    
    // Hover effects
    confirmBtn.addEventListener('mouseenter', function() {
        this.style.transform = 'translateY(-2px)';
        this.style.boxShadow = '0 8px 20px rgba(17, 153, 142, 0.4)';
    });
    
    confirmBtn.addEventListener('mouseleave', function() {
        this.style.transform = 'translateY(0)';
        this.style.boxShadow = 'none';
    });
    
    cancelBtn.addEventListener('mouseenter', function() {
        this.style.transform = 'translateY(-2px)';
        this.style.boxShadow = '0 8px 20px rgba(255, 65, 108, 0.4)';
    });
    
    cancelBtn.addEventListener('mouseleave', function() {
        this.style.transform = 'translateY(0)';
        this.style.boxShadow = 'none';
    });
}

// تابع debounce برای بهینه‌سازی عملکرد
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

// تابع refresh کردن اطلاعات زیردستان
function refreshSubordinates(userId) {
    showNotification('در حال بروزرسانی اطلاعات زیردستان...', 'info');
    
    // شبیه‌سازی API call
    setTimeout(() => {
        showNotification('اطلاعات زیردستان بروزرسانی شد', 'success');
        console.log('Refreshing subordinates for user:', userId);
    }, 2000);
}

// اضافه کردن CSS برای انیمیشن‌های جدید
const newStyles = document.createElement('style');
newStyles.textContent = `
    @keyframes floatParticle {
        0% {
            transform: translateY(100vh) rotate(0deg);
            opacity: 0;
        }
        10% {
            opacity: 1;
        }
        90% {
            opacity: 1;
        }
        100% {
            transform: translateY(-100px) rotate(360deg);
            opacity: 0;
        }
    }
    
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes fadeOutUp {
        from {
            opacity: 1;
            transform: translateY(0);
        }
        to {
            opacity: 0;
            transform: translateY(-30px);
        }
    }
    
    @keyframes loading-placeholder {
        0% {
            background-position: 0 0, 0 10px, 10px -10px, -10px 0px;
        }
        100% {
            background-position: 20px 20px, 20px 30px, 30px 10px, 10px 20px;
        }
    }
    
    .animate-fadeInUp {
        animation: fadeInUp 0.8s ease-out forwards;
    }
    
    .notification {
        font-family: IRANSans, sans-serif;
    }
    
    .loading-spinner {
        width: 40px;
        height: 40px;
        border: 4px solid rgba(255,255,255,0.3);
        border-top: 4px solid #4facfe;
        border-radius: 50%;
        animation: spin 1s linear infinite;
    }
    
    .ripple {
        position: absolute;
        border-radius: 50%;
        background: rgba(255,255,255,0.6);
        transform: scale(0);
        animation: ripple-animation 0.8s ease-out;
        pointer-events: none;
    }
    
    @keyframes ripple-animation {
        to {
            transform: scale(4);
            opacity: 0;
        }
    }
    
    .dark-theme {
        --glass-bg: rgba(0, 0, 0, 0.4);
        --glass-border: rgba(255, 255, 255, 0.05);
    }
    
    .dark-theme .card,
    .dark-theme .small-box {
        background: rgba(0, 0, 0, 0.4) !important;
        border-color: rgba(255, 255, 255, 0.05) !important;
    }
    
    .dark-theme .table {
        background: rgba(0, 0, 0, 0.3);
    }
    
    .dark-theme .table th,
    .dark-theme .table td {
        border-color: rgba(255, 255, 255, 0.05);
    }
    
    /* بهبود انیمیشن‌های موبایل */
    @media (max-width: 768px) {
        .animate-fadeInUp {
            animation-duration: 0.4s;
        }
        
        .card:hover,
        .small-box:hover {
            transform: translateY(-5px) scale(1.01) !important;
        }
        
        .floating-particles {
            display: none !important;
        }
        
        .notification {
            right: 15px !important;
            left: 15px !important;
            max-width: none !important;
        }
        
        .confirm-dialog-content {
            margin: 20px !important;
            padding: 25px !important;
        }
    }
    
    /* بهبود accessibility */
    @media (prefers-reduced-motion: reduce) {
        .animate-fadeInUp,
        .ripple,
        .loading-spinner {
            animation: none !important;
        }
        
        .card:hover,
        .btn:hover,
        .nav-link:hover {
            transform: none !important;
        }
        
        * {
            transition: none !important;
        }
    }
    
    /* بهبود high contrast */
    @media (prefers-contrast: high) {
        .glass-morphism {
            background: rgba(255, 255, 255, 0.95) !important;
            color: black !important;
            border: 2px solid black !important;
        }
        
        .btn {
            border: 2px solid black !important;
            font-weight: bold !important;
        }
        
        .notification {
            border: 3px solid white !important;
        }
    }
    
    /* بهبود print styles */
    @media print {
        .floating-particles,
        .theme-switcher,
        .notification,
        .confirm-dialog,
        .loading-overlay {
            display: none !important;
        }
        
        .glass-morphism {
            background: white !important;
            backdrop-filter: none !important;
            border: 1px solid #ddd !important;
            box-shadow: none !important;
        }
        
        .card,
        .small-box {
            break-inside: avoid;
            margin-bottom: 20px;
        }
    }
`;

document.head.appendChild(newStyles);

// تابع بهینه‌سازی عملکرد
function optimizePerformance() {
    // Lazy loading برای تصاویر
    if ('IntersectionObserver' in window) {
        const imageObserver = new IntersectionObserver((entries, observer) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    const img = entry.target;
                    if (img.dataset.src) {
                        img.src = img.dataset.src;
                        img.removeAttribute('data-src');
                        observer.unobserve(img);
                    }
                }
            });
        });
        
        document.querySelectorAll('img[data-src]').forEach(img => {
            imageObserver.observe(img);
        });
    }
    
    // Preload critical resources
    const criticalResources = [
        '/static/admin/css/jazzmin.css',
        '/static/admin/js/jazzmin.js'
    ];
    
    criticalResources.forEach(resource => {
        const link = document.createElement('link');
        link.rel = 'preload';
        link.href = resource;
        link.as = resource.endsWith('.css') ? 'style' : 'script';
        document.head.appendChild(link);
    });
    
    // Memory cleanup
    window.addEventListener('beforeunload', function() {
        // پاک کردن event listeners
        document.removeEventListener('keydown', arguments.callee);
        
        // پاک کردن timers
        const timers = window.setTimeout(() => {}, 0);
        for (let i = 0; i < timers; i++) {
            window.clearTimeout(i);
            window.clearInterval(i);
        }
    });
}

// اجرای بهینه‌سازی
optimizePerformance();

// تابع مدیریت cache
function manageCacheStorage() {
    if ('caches' in window) {
        const CACHE_NAME = 'jazzmin-admin-v1';
        const urlsToCache = [
            '/static/admin/css/custom_jazzmin.css',
            '/static/admin/js/custom_jazzmin.js',
            '/static/admin/fonts/IRANSans.woff2'
        ];
        
        caches.open(CACHE_NAME)
            .then(cache => {
                return cache.addAll(urlsToCache);
            })
            .catch(error => {
                console.log('Cache storage failed:', error);
            });
    }
}

manageCacheStorage();

// Service Worker registration
if ('serviceWorker' in navigator) {
    window.addEventListener('load', function() {
        navigator.serviceWorker.register('/static/admin/js/sw.js')
            .then(function(registration) {
                console.log('SW registered: ', registration);
            })
            .catch(function(registrationError) {
                console.log('SW registration failed: ', registrationError);
            });
    });
}

// تابع مدیریت offline state
function handleOfflineState() {
    function updateOnlineStatus() {
        const isOnline = navigator.onLine;
        
        if (!isOnline) {
            showNotification('اتصال اینترنت قطع شده است', 'warning', 0);
            document.body.classList.add('offline-mode');
        } else {
            showNotification('اتصال اینترنت برقرار شد', 'success');
            document.body.classList.remove('offline-mode');
        }
    }
    
    window.addEventListener('online', updateOnlineStatus);
    window.addEventListener('offline', updateOnlineStatus);
    
    // بررسی اولیه
    updateOnlineStatus();
}

handleOfflineState();

// تابع مدیریت تاریخ و زمان فارسی
function initializePersianDateTime() {
    const dateElements = document.querySelectorAll('[data-persian-date]');
    
    dateElements.forEach(element => {
        const date = new Date(element.dataset.persianDate);
        const persianDate = new Intl.DateTimeFormat('fa-IR', {
            year: 'numeric',
            month: 'long',
            day: 'numeric',
            hour: '2-digit',
            minute: '2-digit'
        }).format(date);
        
        element.textContent = persianDate;
        element.title = `تاریخ دقیق: ${date.toLocaleString('fa-IR')}`;
    });
    
    // بروزرسانی زمان‌های نسبی
    const relativeTimeElements = document.querySelectorAll('[data-relative-time]');
    
    function updateRelativeTimes() {
        relativeTimeElements.forEach(element => {
            const date = new Date(element.dataset.relativeTime);
            const now = new Date();
            const diffInSeconds = Math.floor((now - date) / 1000);
            
            let relativeTime;
            
            if (diffInSeconds < 60) {
                relativeTime = 'همین الان';
            } else if (diffInSeconds < 3600) {
                const minutes = Math.floor(diffInSeconds / 60);
                relativeTime = `${minutes} دقیقه پیش`;
            } else if (diffInSeconds < 86400) {
                const hours = Math.floor(diffInSeconds / 3600);
                relativeTime = `${hours} ساعت پیش`;
            } else {
                const days = Math.floor(diffInSeconds / 86400);
                relativeTime = `${days} روز پیش`;
            }
            
            element.textContent = relativeTime;
        });
    }
    
    updateRelativeTimes();
    setInterval(updateRelativeTimes, 60000); // بروزرسانی هر دقیقه
}

initializePersianDateTime();

// تابع مدیریت فرم‌های پیشرفته
function enhanceForms() {
    // Auto-save برای فرم‌های طولانی
    const longForms = document.querySelectorAll('form[data-auto-save]');
    
    longForms.forEach(form => {
        const formId = form.id || 'form_' + Date.now();
        const saveKey = `autosave_${formId}`;
        
        // بارگذاری داده‌های ذخیره شده
        const savedData = localStorage.getItem(saveKey);
        if (savedData) {
            try {
                const data = JSON.parse(savedData);
                Object.keys(data).forEach(name => {
                    const field = form.querySelector(`[name="${name}"]`);
                    if (field && field.type !== 'password') {
                        field.value = data[name];
                    }
                });
                
                showNotification('داده‌های ذخیره شده بازیابی شد', 'info');
            } catch (e) {
                console.error('Error loading saved form data:', e);
            }
        }
        
        // ذخیره خودکار
        const saveFormData = debounce(() => {
            const formData = new FormData(form);
            const data = {};
            
            for (let [name, value] of formData.entries()) {
                const field = form.querySelector(`[name="${name}"]`);
                if (field && field.type !== 'password') {
                    data[name] = value;
                }
            }
            
            localStorage.setItem(saveKey, JSON.stringify(data));
            
            // نمایش indicator ذخیره
            let saveIndicator = form.querySelector('.save-indicator');
            if (!saveIndicator) {
                saveIndicator = document.createElement('div');
                saveIndicator.className = 'save-indicator';
                saveIndicator.style.cssText = `
                    position: fixed;
                    top: 20px;
                    left: 20px;
                    background: rgba(17, 153, 142, 0.9);
                    color: white;
                    padding: 8px 16px;
                    border-radius: 20px;
                    font-size: 12px;
                    font-weight: 600;
                    z-index: 1000;
                    opacity: 0;
                    transition: opacity 0.3s ease;
                    backdrop-filter: blur(10px);
                `;
                saveIndicator.textContent = '✓ ذخیره شد';
                document.body.appendChild(saveIndicator);
            }
            
            saveIndicator.style.opacity = '1';
            setTimeout(() => {
                saveIndicator.style.opacity = '0';
            }, 2000);
        }, 2000);
        
        form.addEventListener('input', saveFormData);
        form.addEventListener('change', saveFormData);
        
        // پاک کردن داده‌های ذخیره شده پس از submit موفق
        form.addEventListener('submit', function() {
            setTimeout(() => {
                localStorage.removeItem(saveKey);
            }, 1000);
        });
    });
    
    // Character counter برای textarea ها
    const textareas = document.querySelectorAll('textarea[maxlength]');
    textareas.forEach(textarea => {
        const maxLength = parseInt(textarea.getAttribute('maxlength'));
        
        const counter = document.createElement('div');
        counter.className = 'character-counter';
        counter.style.cssText = `
            text-align: right;
            font-size: 12px;
            color: rgba(255,255,255,0.7);
            margin-top: 5px;
            font-weight: 600;
        `;
        
        textarea.parentNode.appendChild(counter);
        
        function updateCounter() {
            const remaining = maxLength - textarea.value.length;
            counter.textContent = `${remaining} کاراکتر باقی مانده`;
            
            if (remaining < 50) {
                counter.style.color = '#ff416c';
            } else if (remaining < 100) {
                counter.style.color = '#f093fb';
            } else {
                counter.style.color = 'rgba(255,255,255,0.7)';
            }
        }
        
        textarea.addEventListener('input', updateCounter);
        updateCounter();
    });
    
    // Smart validation
    const emailFields = document.querySelectorAll('input[type="email"]');
    emailFields.forEach(field => {
        field.addEventListener('blur', function() {
            const email = this.value.trim();
            if (email && !isValidEmail(email)) {
                this.setCustomValidity('لطفاً یک آدرس ایمیل معتبر وارد کنید');
                this.reportValidity();
            } else {
                this.setCustomValidity('');
            }
        });
    });
    
    const phoneFields = document.querySelectorAll('input[type="tel"]');
    phoneFields.forEach(field => {
        field.addEventListener('input', function() {
            // فرمت خودکار شماره تلفن
            let value = this.value.replace(/\D/g, '');
            if (value.startsWith('98')) {
                value = value.substring(2);
            }
            if (value.startsWith('0')) {
                value = value.substring(1);
            }
            
            if (value.length >= 10) {
                this.value = `09${value.substring(1, 10)}`;
            } else {
                this.value = value;
            }
        });
        
        field.addEventListener('blur', function() {
            const phone = this.value.trim();
            if (phone && !isValidIranianPhone(phone)) {
                this.setCustomValidity('لطفاً یک شماره تلفن معتبر وارد کنید');
                this.reportValidity();
            } else {
                this.setCustomValidity('');
            }
        });
    });
}

enhanceForms();

// توابع validation
function isValidEmail(email) {
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return emailRegex.test(email);
}

function isValidIranianPhone(phone) {
    const phoneRegex = /^09[0-9]{9}$/;
    return phoneRegex.test(phone);
}

// تابع مدیریت shortcuts کیبورد پیشرفته
function initializeAdvancedKeyboardShortcuts() {
    const shortcuts = {
        'ctrl+shift+n': () => {
            const addButton = document.querySelector('a[href*="add/"]');
            if (addButton) addButton.click();
        },
        'ctrl+shift+s': () => {
            const searchInput = document.querySelector('input[type="search"]');
            if (searchInput) {
                searchInput.focus();
                searchInput.select();
            }
        },
        'ctrl+shift+h': () => {
            window.location.href = '/admin/';
        },
        'ctrl+shift+l': () => {
            const logoutLink = document.querySelector('a[href*="logout"]');
            if (logoutLink) logoutLink.click();
        },
        'ctrl+shift+d': () => {
            document.body.classList.toggle('dark-theme');
            const isDark = document.body.classList.contains('dark-theme');
            localStorage.setItem('darkTheme', isDark);
            showNotification(isDark ? 'تم تیره فعال شد' : 'تم روشن فعال شد', 'info');
        }
    };
    
    let pressedKeys = new Set();
    
    document.addEventListener('keydown', function(e) {
        pressedKeys.add(e.key.toLowerCase());
        
        const shortcut = Array.from(pressedKeys).sort().join('+');
        const ctrlShortcut = e.ctrlKey ? 'ctrl+' + Array.from(pressedKeys).filter(k => k !== 'control').sort().join('+') : shortcut;
        
        if (shortcuts[ctrlShortcut]) {
            e.preventDefault();
            shortcuts[ctrlShortcut]();
        }
    });
    
    document.addEventListener('keyup', function(e) {
        pressedKeys.delete(e.key.toLowerCase());
    });
    
    // نمایش راهنمای shortcuts
    const shortcutsHelp = document.createElement('div');
    shortcutsHelp.innerHTML = `
        <button class="shortcuts-help-btn glass-morphism" style="
            position: fixed;
            bottom: 100px;
            right: 30px;
            width: 50px;
            height: 50px;
            border-radius: 50%;
            border: none;
            color: white;
            font-size: 18px;
            cursor: pointer;
            z-index: 1000;
            transition: all 0.3s ease;
        " title="راهنمای میانبرهای کیبورد">
            ⌨️
        </button>
    `;
    
    document.body.appendChild(shortcutsHelp);
    
    const helpBtn = shortcutsHelp.querySelector('.shortcuts-help-btn');
    
    helpBtn.addEventListener('click', function() {
        showShortcutsModal();
    });
    
    helpBtn.addEventListener('mouseenter', function() {
        this.style.transform = 'scale(1.1)';
    });
    
    helpBtn.addEventListener('mouseleave', function() {
        this.style.transform = 'scale(1)';
    });
}

function showShortcutsModal() {
    const modal = document.createElement('div');
    modal.innerHTML = `
        <div class="shortcuts-modal-backdrop" style="
            position: fixed;
            top: 0;
            left: 0;
            width: 100%;
            height: 100%;
            background: rgba(0,0,0,0.5);
            backdrop-filter: blur(10px);
            z-index: 10003;
            display: flex;
            justify-content: center;
            align-items: center;
            opacity: 0;
            transition: opacity 0.3s ease;
        ">
            <div class="shortcuts-modal-content glass-morphism" style="
                background: rgba(255,255,255,0.1);
                backdrop-filter: blur(20px);
                border: 1px solid rgba(255,255,255,0.2);
                border-radius: 20px;
                padding: 30px;
                max-width: 500px;
                width: 90%;
                max-height: 80vh;
                overflow-y: auto;
                transform: scale(0.8);
                transition: transform 0.3s ease;
            ">
                <h3 style="color: white; margin: 0 0 20px 0; text-align: center;">میانبرهای کیبورد</h3>
                <div class="shortcuts-list" style="color: white;">
                    <div class="shortcut-item" style="display: flex; justify-content: space-between; padding: 10px 0; border-bottom: 1px solid rgba(255,255,255,0.1);">
                        <span>افزودن رکورد جدید</span>
                        <kbd style="background: rgba(255,255,255,0.2); padding: 4px 8px; border-radius: 4px; font-size: 12px;">Ctrl + Shift + N</kbd>
                    </div>
                    <div class="shortcut-item" style="display: flex; justify-content: space-between; padding: 10px 0; border-bottom: 1px solid rgba(255,255,255,0.1);">
                        <span>جستجو</span>
                        <kbd style="background: rgba(255,255,255,0.2); padding: 4px 8px; border-radius: 4px; font-size: 12px;">Ctrl + Shift + S</kbd>
                    </div>
                    <div class="shortcut-item" style="display: flex; justify-content: space-between; padding: 10px 0; border-bottom: 1px solid rgba(255,255,255,0.1);">
                        <span>صفحه اصلی</span>
                        <kbd style="background: rgba(255,255,255,0.2); padding: 4px 8px; border-radius: 4px; font-size: 12px;">Ctrl + Shift + H</kbd>
                    </div>
                    <div class="shortcut-item" style="display: flex; justify-content: space-between; padding: 10px 0; border-bottom: 1px solid rgba(255,255,255,0.1);">
                        <span>تغییر تم</span>
                        <kbd style="background: rgba(255,255,255,0.2); padding: 4px 8px; border-radius: 4px; font-size: 12px;">Ctrl + Shift + D</kbd>
                    </div>
                    <div class="shortcut-item" style="display: flex; justify-content: space-between; padding: 10px 0; border-bottom: 1px solid rgba(255,255,255,0.1);">
                        <span>ذخیره فرم</span>
                        <kbd style="background: rgba(255,255,255,0.2); padding: 4px 8px; border-radius: 4px; font-size: 12px;">Ctrl + S</kbd>
                    </div>
                    <div class="shortcut-item" style="display: flex; justify-content: space-between; padding: 10px 0;">
                        <span>بستن مودال</span>
                        <kbd style="background: rgba(255,255,255,0.2); padding: 4px 8px; border-radius: 4px; font-size: 12px;">Escape</kbd>
                    </div>
                </div>
                <div style="text-align: center; margin-top: 20px;">
                    <button class="close-shortcuts-modal" style="
                        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                        color: white;
                        border: none;
                        padding: 12px 25px;
                        border-radius: 12px;
                        font-weight: 600;
                        cursor: pointer;
                        transition: all 0.3s ease;
                    ">بستن</button>
                </div>
            </div>
        </div>
    `;
    
    document.body.appendChild(modal);
    
    const backdrop = modal.querySelector('.shortcuts-modal-backdrop');
    const content = modal.querySelector('.shortcuts-modal-content');
    const closeBtn = modal.querySelector('.close-shortcuts-modal');
    
    setTimeout(() => {
        backdrop.style.opacity = '1';
        content.style.transform = 'scale(1)';
    }, 10);
    
    function closeModal() {
        backdrop.style.opacity = '0';
        content.style.transform = 'scale(0.8)';
        setTimeout(() => {
            if (modal.parentNode) {
                modal.remove();
            }
        }, 300);
    }
    
    closeBtn.addEventListener('click', closeModal);
    backdrop.addEventListener('click', function(e) {
        if (e.target === backdrop) {
            closeModal();
        }
    });
    
    document.addEventListener('keydown', function escapeHandler(e) {
        if (e.key === 'Escape') {
            closeModal();
            document.removeEventListener('keydown', escapeHandler);
        }
    });
}

initializeAdvancedKeyboardShortcuts();

// اعلان موفقیت بارگذاری
console.log('🎉 Jazzmin Admin Panel با موفقیت بارگذاری شد!');
console.log('✨ تمامی ویژگی‌های پیشرفته فعال شدند');
console.log('⌨️ برای مشاهده میانبرهای کیبورد روی آیکون کیبورد کلیک کنید');

// نمایش پیام خوشامدگویی
setTimeout(() => {
    showNotification('به پنل مدیریت خوش آمدید! 🎉', 'success', 3000);
}, 1000);


