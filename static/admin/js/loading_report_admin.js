// جاوااسکریپت سفارشی برای ادمین گزارش بارگیری

(function($) {
    'use strict';

    // تابع اصلی که بعد از لود شدن DOM اجرا می‌شود
    $(document).ready(function() {
        initDynamicJSONFields();
        addJSONHelpers();
        validateJSONFields();
    });

    // مقداردهی اولیه فیلدهای JSON دینامیک
    function initDynamicJSONFields() {
        $('.dynamic-json-field').each(function() {
            var $field = $(this);
            var fieldType = $field.data('field-type');
            
            // اضافه کردن دکمه‌های کمکی
            addJSONButtons($field, fieldType);
            
            // اضافه کردن event listener برای اعتبارسنجی
            $field.on('blur', function() {
                validateJSONField($(this));
            });
        });
    }

    // اضافه کردن دکمه‌های کمکی برای فیلدهای JSON
    function addJSONButtons($field, fieldType) {
        var $container = $('<div class="json-field-container"></div>');
        $field.wrap($container);
        
        var $buttonContainer = $('<div class="json-buttons"></div>');
        
        // دکمه اضافه کردن آیتم جدید
        var $addButton = $('<button type="button" class="json-add-button">اضافه کردن ' + getFieldTypeLabel(fieldType) + ' جدید</button>');
        $addButton.on('click', function() {
            addNewJSONItem($field, fieldType);
        });
        
        // دکمه فرمت کردن JSON
        var $formatButton = $('<button type="button" class="json-add-button" style="margin-right: 10px;">فرمت کردن JSON</button>');
        $formatButton.on('click', function() {
            formatJSON($field);
        });
        
        // دکمه پاک کردن
        var $clearButton = $('<button type="button" class="json-add-button" style="margin-right: 10px; background: #dc3545;">پاک کردن همه</button>');
        $clearButton.on('click', function() {
            if (confirm('آیا مطمئن هستید که می‌خواهید همه آیتم‌ها را پاک کنید؟')) {
                $field.val('[]');
                validateJSONField($field);
            }
        });
        
        $buttonContainer.append($addButton);
        $buttonContainer.append($formatButton);
        $buttonContainer.append($clearButton);
        
        $field.after($buttonContainer);
    }

    // دریافت برچسب نوع فیلد
    function getFieldTypeLabel(fieldType) {
        var labels = {
            'brand': 'مارک',
            'size': 'سایز',
            'melt': 'ذوب',
            'length': 'طول'
        };
        return labels[fieldType] || 'آیتم';
    }

    // اضافه کردن آیتم جدید به JSON
    function addNewJSONItem($field, fieldType) {
        var currentValue = $field.val().trim();
        var jsonData = [];
        
        // پارس کردن JSON موجود
        if (currentValue && currentValue !== '[]') {
            try {
                jsonData = JSON.parse(currentValue);
            } catch (e) {
                jsonData = [];
            }
        }
        
        // ایجاد آیتم جدید بر اساس نوع فیلد
        var newItem = createNewItem(fieldType);
        if (newItem) {
            jsonData.push(newItem);
            $field.val(JSON.stringify(jsonData, null, 2));
            validateJSONField($field);
        }
    }

    // ایجاد آیتم جدید بر اساس نوع
    function createNewItem(fieldType) {
        var value, count;
        
        switch (fieldType) {
            case 'brand':
                value = prompt('نام مارک را وارد کنید:');
                if (!value) return null;
                count = prompt('تعداد شاخه را وارد کنید:');
                if (!count || isNaN(count) || parseInt(count) <= 0) {
                    alert('تعداد شاخه باید عدد مثبت باشد');
                    return null;
                }
                return { name: value, count: parseInt(count) };
                
            case 'size':
                value = prompt('سایز را وارد کنید:');
                if (!value) return null;
                count = prompt('تعداد شاخه را وارد کنید:');
                if (!count || isNaN(count) || parseInt(count) <= 0) {
                    alert('تعداد شاخه باید عدد مثبت باشد');
                    return null;
                }
                return { size: value, count: parseInt(count) };
                
            case 'melt':
                value = prompt('شماره ذوب را وارد کنید:');
                if (!value) return null;
                count = prompt('تعداد شاخه را وارد کنید:');
                if (!count || isNaN(count) || parseInt(count) <= 0) {
                    alert('تعداد شاخه باید عدد مثبت باشد');
                    return null;
                }
                return { melt_number: value, count: parseInt(count) };
                
            case 'length':
                value = prompt('طول را وارد کنید:');
                if (!value || isNaN(value) || parseFloat(value) <= 0) {
                    alert('طول باید عدد مثبت باشد');
                    return null;
                }
                count = prompt('تعداد شاخه را وارد کنید:');
                if (!count || isNaN(count) || parseInt(count) <= 0) {
                    alert('تعداد شاخه باید عدد مثبت باشد');
                    return null;
                }
                return { length: parseFloat(value), count: parseInt(count) };
                
            default:
                return null;
        }
    }

    // فرمت کردن JSON
    function formatJSON($field) {
        var currentValue = $field.val().trim();
        if (!currentValue) {
            $field.val('[]');
            return;
        }
        
        try {
            var jsonData = JSON.parse(currentValue);
            $field.val(JSON.stringify(jsonData, null, 2));
            showValidationMessage($field, 'JSON با موفقیت فرمت شد', 'success');
        } catch (e) {
            showValidationMessage($field, 'فرمت JSON نامعتبر است', 'error');
        }
    }

    // اعتبارسنجی فیلد JSON
    function validateJSONField($field) {
        var currentValue = $field.val().trim();
        
        // پاک کردن پیام‌های قبلی
        $field.siblings('.validation-error, .validation-success').remove();
        
        if (!currentValue || currentValue === '[]') {
            return true;
        }
        
        try {
            var jsonData = JSON.parse(currentValue);
            
            if (!Array.isArray(jsonData)) {
                showValidationMessage($field, 'داده باید آرایه باشد', 'error');
                return false;
            }
            
            // اعتبارسنجی هر آیتم
            var fieldType = $field.data('field-type');
            var totalCount = 0;
            
            for (var i = 0; i < jsonData.length; i++) {
                var item = jsonData[i];
                var validation = validateJSONItem(item, fieldType, i + 1);
                
                if (!validation.valid) {
                    showValidationMessage($field, validation.message, 'error');
                    return false;
                }
                
                totalCount += parseInt(item.count);
            }
            
            // نمایش مجموع
            showValidationMessage($field, 'معتبر - مجموع شاخه‌ها: ' + totalCount, 'success');
            return true;
            
        } catch (e) {
            showValidationMessage($field, 'فرمت JSON نامعتبر است', 'error');
            return false;
        }
    }

    // اعتبارسنجی یک آیتم JSON
    function validateJSONItem(item, fieldType, index) {
        if (typeof item !== 'object' || item === null) {
            return { valid: false, message: 'آیتم ' + index + ' باید شیء باشد' };
        }
        
        if (!item.hasOwnProperty('count') || !Number.isInteger(item.count) || item.count <= 0) {
            return { valid: false, message: 'تعداد شاخه در آیتم ' + index + ' نامعتبر است' };
        }
        
        switch (fieldType) {
            case 'brand':
                if (!item.hasOwnProperty('name') || typeof item.name !== 'string' || !item.name.trim()) {
                    return { valid: false, message: 'نام مارک در آیتم ' + index + ' نامعتبر است' };
                }
                break;
                
            case 'size':
                if (!item.hasOwnProperty('size') || typeof item.size !== 'string' || !item.size.trim()) {
                    return { valid: false, message: 'سایز در آیتم ' + index + ' نامعتبر است' };
                }
                break;
                
            case 'melt':
                if (!item.hasOwnProperty('melt_number') || typeof item.melt_number !== 'string' || !item.melt_number.trim()) {
                    return { valid: false, message: 'شماره ذوب در آیتم ' + index + ' نامعتبر است' };
                }
                break;
                
            case 'length':
                if (!item.hasOwnProperty('length') || typeof item.length !== 'number' || item.length <= 0) {
                    return { valid: false, message: 'طول در آیتم ' + index + ' نامعتبر است' };
                }
                break;
        }
        
        return { valid: true };
    }

    // نمایش پیام اعتبارسنجی
    function showValidationMessage($field, message, type) {
        $field.siblings('.validation-error, .validation-success').remove();
        
        var className = type === 'error' ? 'validation-error' : 'validation-success';
        var $message = $('<div class="' + className + '">' + message + '</div>');
        
        $field.after($message);
        
        // حذف خودکار پیام بعد از 5 ثانیه
        setTimeout(function() {
            $message.fadeOut(function() {
                $message.remove();
            });
        }, 5000);
    }

    // اضافه کردن راهنماهای JSON
    function addJSONHelpers() {
        $('.dynamic-json-field').each(function() {
            var $field = $(this);
            var fieldType = $field.data('field-type');
            
            var example = getJSONExample(fieldType);
            var $helpText = $('<div class="json-help-text">');
            $helpText.html('<strong>مثال:</strong><div class="json-example">' + example + '</div>');
            
            $field.after($helpText);
        });
    }

    // دریافت مثال JSON برای هر نوع فیلد
    function getJSONExample(fieldType) {
        var examples = {
            'brand': '[<br>  {"name": "مارک A", "count": 10},<br>  {"name": "مارک B", "count": 15}<br>]',
            'size': '[<br>  {"size": "12mm", "count": 20},<br>  {"size": "14mm", "count": 5}<br>]',
            'melt': '[<br>  {"melt_number": "500", "count": 15},<br>  {"melt_number": "501", "count": 10}<br>]',
            'length': '[<br>  {"length": 6.0, "count": 12},<br>  {"length": 12.0, "count": 13}<br>]'
        };
        return examples[fieldType] || '[]';
    }

    // اعتبارسنجی همه فیلدهای JSON
    function validateJSONFields() {
        $('.dynamic-json-field').each(function() {
            validateJSONField($(this));
        });
    }

})(django.jQuery);

// admin/js/loading_report_admin.js

function setArrivalTime(objectId) {
    const notes = prompt('یادداشت برای زمان رسیدن (اختیاری):');
    if (notes !== null) {
        fetch(`/admin/loading_reports/loadingreport/${objectId}/set-arrival-time/`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/x-www-form-urlencoded',
                'X-CSRFToken': document.querySelector('[name=csrfmiddlewaretoken]').value
            },
            body: `notes=${encodeURIComponent(notes)}`
        })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                alert(data.message);
                location.reload();
            } else {
                alert('خطا: ' + data.message);
            }
        })
        .catch(error => {
            alert('خطا در ارسال درخواست');
        });
    }
}

function setEntryTime(objectId) {
    const notes = prompt('یادداشت برای زمان ورود (اختیاری):');
    if (notes !== null) {
        fetch(`/admin/loading_reports/loadingreport/${objectId}/set-entry-time/`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/x-www-form-urlencoded',
                'X-CSRFToken': document.querySelector('[name=csrfmiddlewaretoken]').value
            },
            body: `notes=${encodeURIComponent(notes)}`
        })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                alert(data.message);
                location.reload();
            } else {
                alert('خطا: ' + data.message);
            }
        })
        .catch(error => {
            alert('خطا در ارسال درخواست');
        });
    }
}

function setDischargeTime(objectId) {
    const notes = prompt('یادداشت برای زمان ترخیص (اختیاری):');
    if (notes !== null) {
        fetch(`/admin/loading_reports/loadingreport/${objectId}/set-discharge-time/`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/x-www-form-urlencoded',
                'X-CSRFToken': document.querySelector('[name=csrfmiddlewaretoken]').value
            },
            body: `notes=${encodeURIComponent(notes)}`
        })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                alert(data.message);
                location.reload();
            } else {
                alert('خطا: ' + data.message);
            }
        })
        .catch(error => {
            alert('خطا در ارسال درخواست');
        });
    }
}

// فایل: static/admin/js/loading_report_admin.js

function setArrivalTime(objectId) {
    const notes = prompt('یادداشت برای زمان رسیدن (اختیاری):');
    if (notes !== null) {  // اگر کاربر Cancel نزده باشد
        fetch(`/admin/loading/loadingreport/${objectId}/set-arrival-time/`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/x-www-form-urlencoded',
                'X-CSRFToken': document.querySelector('[name=csrfmiddlewaretoken]').value,
                'X-Requested-With': 'XMLHttpRequest'
            },
            body: `notes=${encodeURIComponent(notes)}`
        })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                alert(data.message);
                location.reload();
            } else {
                alert('خطا: ' + data.message);
            }
        })
        .catch(error => {
            alert('خطا در ارتباط با سرور: ' + error);
        });
    }
}

function setEntryTime(objectId) {
    const notes = prompt('یادداشت برای زمان ورود (اختیاری):');
    if (notes !== null) {  // اگر کاربر Cancel نزده باشد
        fetch(`/admin/loading/loadingreport/${objectId}/set-entry-time/`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/x-www-form-urlencoded',
                'X-CSRFToken': document.querySelector('[name=csrfmiddlewaretoken]').value,
                'X-Requested-With': 'XMLHttpRequest'
            },
            body: `notes=${encodeURIComponent(notes)}`
        })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                alert(data.message);
                location.reload();
            } else {
                alert('خطا: ' + data.message);
            }
        })
        .catch(error => {
            alert('خطا در ارتباط با سرور: ' + error);
        });
    }
}

function setDischargeTime(objectId) {
    const notes = prompt('یادداشت برای زمان ترخیص (اختیاری):');
    if (notes !== null) {  // اگر کاربر Cancel نزده باشد
        fetch(`/admin/loading/loadingreport/${objectId}/set-discharge-time/`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/x-www-form-urlencoded',
                'X-CSRFToken': document.querySelector('[name=csrfmiddlewaretoken]').value,
                'X-Requested-With': 'XMLHttpRequest'
            },
            body: `notes=${encodeURIComponent(notes)}`
        })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                alert(data.message);
                location.reload();
            } else {
                alert('خطا: ' + data.message);
            }
        })
        .catch(error => {
            alert('خطا در ارتباط با سرور: ' + error);
        });
    }
}

// اضافه کردن event listener برای فرم
document.addEventListener('DOMContentLoaded', function() {
    // بهبود نمایش فیلدهای JSON
    const jsonFields = document.querySelectorAll('textarea[name$="_details"]');
    jsonFields.forEach(field => {
        field.style.fontFamily = 'monospace';
        field.style.fontSize = '12px';
        
        // اضافه کردن راهنما
        const helpText = document.createElement('div');
        helpText.style.fontSize = '11px';
        helpText.style.color = '#666';
        helpText.style.marginTop = '5px';
        helpText.innerHTML = 'فرمت: [{"name": "نام", "count": تعداد}, ...]';
        field.parentNode.appendChild(helpText);
    });
    
    // بهبود نمایش فیلدهای زمانی
    const timeFields = document.querySelectorAll('input[type="datetime-local"]');
    timeFields.forEach(field => {
        field.addEventListener('change', function() {
            // نمایش پیام تأیید تغییر زمان
            const fieldName = this.name;
            const fieldLabel = this.closest('.form-row').querySelector('label').textContent;
            console.log(`تغییر ${fieldLabel}: ${this.value}`);
        });
    });
});

// توابع برای ثبت زمان‌ها
function setArrivalTime(objectId) {
    const notes = prompt('یادداشت برای زمان رسیدن (اختیاری):');
    if (notes !== null) {
        fetch(`/admin/loading/loadingreport/${objectId}/set-arrival-time/`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/x-www-form-urlencoded',
                'X-CSRFToken': document.querySelector('[name=csrfmiddlewaretoken]').value
            },
            body: `notes=${encodeURIComponent(notes)}`
        })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                alert('✅ ' + data.message);
                location.reload();
            } else {
                alert('❌ ' + data.message);
            }
        })
        .catch(error => {
            alert('خطا در ارتباط با سرور');
            console.error('Error:', error);
        });
    }
}

function setEntryTime(objectId) {
    const notes = prompt('یادداشت برای زمان ورود (اختیاری):');
    if (notes !== null) {
        fetch(`/admin/loading/loadingreport/${objectId}/set-entry-time/`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/x-www-form-urlencoded',
                'X-CSRFToken': document.querySelector('[name=csrfmiddlewaretoken]').value
            },
            body: `notes=${encodeURIComponent(notes)}`
        })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                alert('✅ ' + data.message);
                location.reload();
            } else {
                alert('❌ ' + data.message);
            }
        })
        .catch(error => {
            alert('خطا در ارتباط با سرور');
            console.error('Error:', error);
        });
    }
}

function setDischargeTime(objectId) {
    const notes = prompt('یادداشت برای زمان ترخیص (اختیاری):');
    if (notes !== null) {
        fetch(`/admin/loading/loadingreport/${objectId}/set-discharge-time/`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/x-www-form-urlencoded',
                'X-CSRFToken': document.querySelector('[name=csrfmiddlewaretoken]').value
            },
            body: `notes=${encodeURIComponent(notes)}`
        })
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                alert('✅ ' + data.message);
                location.reload();
            } else {
                alert('❌ ' + data.message);
            }
        })
        .catch(error => {
            alert('خطا در ارتباط با سرور');
            console.error('Error:', error);
        });
    }
}
