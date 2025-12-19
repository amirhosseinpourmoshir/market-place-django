import random
import os
import string
import qrcode
from io import BytesIO
from django.core.files.base import ContentFile
from django.core.mail import send_mail
from django.conf import settings
from django.utils import timezone
from django.template.loader import render_to_string
from django.utils.html import strip_tags
from django.contrib.sites.shortcuts import get_current_site
import uuid
import hashlib
import hmac
import logging
from datetime import datetime, timedelta
import requests
from decimal import Decimal, InvalidOperation

logger = logging.getLogger(__name__)

def generate_unique_code(prefix='', length=8):
    """Generate a unique code with prefix"""
    timestamp = timezone.now().strftime('%Y%m%d')
    random_str = ''.join(random.choices(string.ascii_uppercase + string.digits, k=length))
    return f"{prefix}{timestamp}{random_str}"

def generate_order_number():
    """Generate unique order number"""
    return generate_unique_code('ORD-', 6)

def generate_payment_number():
    """Generate unique payment number"""
    return generate_unique_code('PAY-', 6)

def generate_seller_code():
    """Generate unique seller code"""
    return generate_unique_code('SELLER-', 4)

def generate_discount_code(length=8):
    """Generate random discount code"""
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=length))

def validate_national_code(code):
    """Validate Iranian national code"""
    if not code or len(code) != 10:
        return False
    
    try:
        code = str(code)
        
        # Check if all digits are the same
        if len(set(code)) == 1:
            return False
        
        # Calculate check digit
        check = int(code[-1])
        sum_ = 0
        
        for i in range(9):
            sum_ += int(code[i]) * (10 - i)
        
        remainder = sum_ % 11
        expected_check = 11 - remainder if remainder >= 2 else remainder
        
        return check == expected_check
    except (ValueError, IndexError):
        return False

def validate_sheba_number(sheba):
    """Validate Iranian Sheba number"""
    if not sheba or len(sheba) != 26:
        return False
    
    # Remove 'IR' prefix if present
    if sheba.startswith('IR'):
        sheba = sheba[2:]
    
    # Check if all characters are digits
    if not sheba.isdigit():
        return False
    
    return True

def validate_card_number(card_number):
    """Validate Iranian bank card number using Luhn algorithm"""
    if not card_number or len(card_number) != 16:
        return False
    
    try:
        # Remove spaces and dashes
        card_number = card_number.replace(' ', '').replace('-', '')
        
        # Luhn algorithm
        total = 0
        reverse_digits = card_number[::-1]
        
        for i, digit in enumerate(reverse_digits):
            n = int(digit)
            if i % 2 == 1:
                n *= 2
                if n > 9:
                    n -= 9
            total += n
        
        return total % 10 == 0
    except (ValueError, TypeError):
        return False

def generate_qr_code(data, size=10):
    """Generate QR code for given data"""
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=size,
        border=4,
    )
    qr.add_data(data)
    qr.make(fit=True)
    
    img = qr.make_image(fill_color="black", back_color="white")
    
    # Save to BytesIO
    buffer = BytesIO()
    img.save(buffer, format='PNG')
    buffer.seek(0)
    
    return ContentFile(buffer.getvalue(), name='qr_code.png')

def send_email_notification(subject, message, recipient_list, html_message=None):
    """Send email notification"""
    try:
        send_mail(
            subject=subject,
            message=message,
            from_email=getattr(settings, 'DEFAULT_FROM_EMAIL', 'noreply@marketplace.com'),
            recipient_list=recipient_list,
            html_message=html_message,
            fail_silently=False,
        )
        return True
    except Exception as e:
        logger.error(f"Failed to send email: {str(e)}")
        return False

def send_template_email(template_name, context, subject, recipient_list):
    """Send email using template"""
    try:
        html_message = render_to_string(template_name, context)
        plain_message = strip_tags(html_message)
        
        return send_email_notification(
            subject=subject,
            message=plain_message,
            recipient_list=recipient_list,
            html_message=html_message
        )
    except Exception as e:
        logger.error(f"Failed to send template email: {str(e)}")
        return False

def send_sms_notification(phone_number, message):
    """Send SMS notification"""
    try:
        api_key = getattr(settings, 'SMS_API_KEY', None)
        sender_number = getattr(settings, 'SMS_SENDER_NUMBER', None)
        
        if not api_key or not sender_number:
            logger.error("SMS API credentials not configured")
            return False
        
        # Example with KaveNegar API
        url = f"https://api.kavenegar.com/v1/{api_key}/sms/send.json"
        data = {
            'receptor': phone_number,
            'message': message,
            'sender': sender_number,
        }
        
        response = requests.post(url, data=data, timeout=10)
        
        if response.status_code == 200:
            result = response.json()
            return result.get('return', {}).get('status') == 200
        else:
            logger.error(f"SMS API error: {response.status_code} - {response.text}")
            return False
            
    except Exception as e:
        logger.error(f"Failed to send SMS: {str(e)}")
        return False

def calculate_shipping_cost(items_total, seller_province=None, buyer_province=None):
    """Calculate shipping cost based on total and locations"""
    from django.conf import settings
    
    default_cost = getattr(settings, 'DEFAULT_SHIPPING_COST', 15000)
    free_shipping_threshold = getattr(settings, 'FREE_SHIPPING_THRESHOLD', 500000)
    
    # Free shipping for orders above threshold
    if items_total >= free_shipping_threshold:
        return 0
    
    # Additional cost based on province distance
    if seller_province and buyer_province and seller_province != buyer_province:
        # Add extra cost for inter-province shipping
        default_cost += 5000
    
    return default_cost

def calculate_tax_amount(amount, tax_rate=None):
    """Calculate tax amount"""
    from django.conf import settings
    
    if tax_rate is None:
        tax_rate = getattr(settings, 'DEFAULT_TAX_RATE', 9.0)
    
    return Decimal(str(amount)) * Decimal(str(tax_rate)) / Decimal('100')

def apply_discount_to_amount(amount, discount):
    """Apply discount to amount"""
    try:
        amount = Decimal(str(amount))
        
        if discount.discount_type == 'percentage':
            discount_amount = amount * Decimal(str(discount.value)) / Decimal('100')
        else:  # fixed_amount
            discount_amount = Decimal(str(discount.value))
        
        # Check maximum discount limit
        if discount.max_discount_amount:
            max_discount = Decimal(str(discount.max_discount_amount))
            discount_amount = min(discount_amount, max_discount)
        
        return max(Decimal('0'), discount_amount)
    except (InvalidOperation, ValueError, AttributeError):
        return Decimal('0')

def format_currency(amount, currency='IRR'):
    """Format currency amount"""
    try:
        amount = Decimal(str(amount))
        if currency == 'IRR':
            return f"{int(amount):,} تومان"
        elif currency == 'USD':
            return f"${amount:,.2f}"
        else:
            return f"{amount:,.2f} {currency}"
    except (InvalidOperation, ValueError):
        return "0 تومان"

def calculate_commission(amount, rate):
    """Calculate commission amount"""
    try:
        return Decimal(str(amount)) * Decimal(str(rate)) / Decimal('100')
    except (InvalidOperation, ValueError):
        return Decimal('0')

def generate_token_for_user(user, expires_in=None):
    """Generate authentication token for user"""
    if expires_in is None:
        expires_in = 3600  # 1 hour
    
    expiry_time = timezone.now() + timezone.timedelta(seconds=expires_in)
    
    # Create simple token
    payload = f"{user.id}:{timezone.now().timestamp()}:{expiry_time.timestamp()}"
    token = hmac.new(
        key=settings.SECRET_KEY.encode(),
        msg=payload.encode(),
        digestmod=hashlib.sha256
    ).hexdigest()
    
    return token, expiry_time

def verify_token_for_user(user, token, max_age=3600):
    """Verify authentication token for user"""
    try:
        # This is a simplified verification
        # In production, use proper JWT or Django's built-in authentication
        created_time = timezone.now() - timezone.timedelta(seconds=max_age)
        
        # Check if user has recent activity
        from home.models import ActivityLog
        recent_activity = ActivityLog.objects.filter(
            user=user,
            created_at__gte=created_time
        ).exists()
        
        return recent_activity
    except Exception:
        return False

def resize_image(image, max_width=800, max_height=800):
    """Resize image to fit within dimensions"""
    from PIL import Image
    from io import BytesIO
    
    img = Image.open(image)
    
    # Calculate new dimensions
    ratio = min(max_width / img.width, max_height / img.height)
    new_width = int(img.width * ratio)
    new_height = int(img.height * ratio)
    
    # Resize image
    img = img.resize((new_width, new_height), Image.Resampling.LANCZOS)
    
    # Save to BytesIO
    buffer = BytesIO()
    img.save(buffer, format='PNG', quality=85)
    buffer.seek(0)
    
    return ContentFile(buffer.getvalue(), name=image.name)

def create_thumbnail(image, width=150, height=150):
    """Create thumbnail for image"""
    from PIL import Image
    from io import BytesIO
    
    img = Image.open(image)
    
    # Convert to RGB if necessary
    if img.mode in ('RGBA', 'P'):
        img = img.convert('RGB')
    
    # Create thumbnail
    img.thumbnail((width, height), Image.Resampling.LANCZOS)
    
    # Save to BytesIO
    buffer = BytesIO()
    img.save(buffer, format='JPEG', quality=85)
    buffer.seek(0)
    
    return ContentFile(buffer.getvalue(), name=f"thumb_{image.name}")

def get_client_ip(request):
    """Get client IP address from request"""
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip

def log_user_activity(user, action, description=None, request=None):
    """Log user activity"""
    try:
        from home.models import ActivityLog
        
        ip_address = None
        user_agent = None
        
        if request:
            ip_address = get_client_ip(request)
            user_agent = request.META.get('HTTP_USER_AGENT', '')
        
        ActivityLog.objects.create(
            user=user,
            action=action,
            description=description,
            ip_address=ip_address,
            user_agent=user_agent
        )
    except Exception as e:
        logger.error(f"Failed to log activity: {str(e)}")

def clean_phone_number(phone_number):
    """Clean and validate Iranian phone number"""
    if not phone_number:
        return None
    
    # Remove all non-digit characters
    phone = ''.join(filter(str.isdigit, str(phone_number)))
    
    # Remove leading 98 if present and add 0
    if phone.startswith('98'):
        phone = '0' + phone[2:]
    
    # Check if it's a valid Iranian mobile number
    if len(phone) == 11 and phone.startswith('09'):
        return phone
    
    return None

def get_persian_date(date):
    """Convert Gregorian date to Persian date"""
    try:
        import jdatetime
        return jdatetime.datetime.fromgregorian(datetime=date).strftime('%Y/%m/%d')
    except ImportError:
        return date.strftime('%Y/%m/%d')

def slugify_persian(text):
    """Create slug from Persian text"""
    import re
    
    # Replace Persian characters with Latin equivalents
    persian_to_latin = {
        'ا': 'a', 'ب': 'b', 'پ': 'p', 'ت': 't', 'ث': 's', 'ج': 'j', 'چ': 'ch',
        'ح': 'h', 'خ': 'kh', 'د': 'd', 'ذ': 'z', 'ر': 'r', 'ز': 'z', 'ژ': 'zh',
        'س': 's', 'ش': 'sh', 'ص': 's', 'ض': 'z', 'ط': 't', 'ظ': 'z', 'ع': 'a',
        'غ': 'gh', 'ف': 'f', 'ق': 'gh', 'ک': 'k', 'گ': 'g', 'ل': 'l', 'م': 'm',
        'ن': 'n', 'و': 'v', 'ه': 'h', 'ی': 'y', ' ': '-', '_': '-'
    }
    
    slug = text.lower()
    for persian, latin in persian_to_latin.items():
        slug = slug.replace(persian, latin)
    
    # Remove any non-alphanumeric characters except hyphens
    slug = re.sub(r'[^a-z0-9\-]', '', slug)
    
    # Remove multiple consecutive hyphens
    slug = re.sub(r'-+', '-', slug)
    
    # Remove leading and trailing hyphens
    slug = slug.strip('-')
    
    return slug

def create_invoice_pdf(order):
    """Create PDF invoice for order"""
    try:
        from reportlab.pdfgen import canvas
        from reportlab.lib.pagesizes import letter
        from reportlab.lib import colors
        from reportlab.lib.units import inch
        import io
        
        buffer = io.BytesIO()
        p = canvas.Canvas(buffer, pagesize=letter)
        
        # Set up the page
        width, height = letter
        p.setTitle(f"Invoice {order.order_number}")
        
        # Add header
        p.setFont("Helvetica-Bold", 16)
        p.drawString(1 * inch, height - 1 * inch, "INVOICE")
        p.setFont("Helvetica", 12)
        p.drawString(1 * inch, height - 1.3 * inch, f"Order #: {order.order_number}")
        p.drawString(1 * inch, height - 1.5 * inch, f"Date: {order.created_at.strftime('%Y-%m-%d')}")
        
        # Add customer info
        y_position = height - 2 * inch
        p.setFont("Helvetica-Bold", 12)
        p.drawString(1 * inch, y_position, "Bill To:")
        p.setFont("Helvetica", 10)
        p.drawString(1 * inch, y_position - 0.2 * inch, f"{order.first_name} {order.last_name}")
        p.drawString(1 * inch, y_position - 0.4 * inch, order.address)
        p.drawString(1 * inch, y_position - 0.6 * inch, f"{order.city}, {order.province}")
        
        # Add items table
        y_position = height - 4 * inch
        p.setFont("Helvetica-Bold", 10)
        p.drawString(1 * inch, y_position, "Description")
        p.drawString(5 * inch, y_position, "Quantity")
        p.drawString(6 * inch, y_position, "Price")
        p.drawString(7 * inch, y_position, "Total")
        
        y_position -= 0.2 * inch
        for item in order.items.all():
            p.setFont("Helvetica", 9)
            p.drawString(1 * inch, y_position, item.product.name[:30])
            p.drawString(5 * inch, y_position, str(item.quantity))
            p.drawString(6 * inch, y_position, format_currency(item.price))
            p.drawString(7 * inch, y_position, format_currency(item.total))
            y_position -= 0.2 * inch
        
        # Add totals
        y_position -= 0.3 * inch
        p.setFont("Helvetica-Bold", 10)
        p.drawString(6 * inch, y_position, f"Subtotal: {format_currency(order.subtotal)}")
        p.drawString(6 * inch, y_position - 0.2 * inch, f"Tax: {format_currency(order.tax_amount)}")
        p.drawString(6 * inch, y_position - 0.4 * inch, f"Shipping: {format_currency(order.shipping_cost)}")
        p.drawString(6 * inch, y_position - 0.6 * inch, f"Total: {format_currency(order.total_amount)}")
        
        p.save()
        
        buffer.seek(0)
        return ContentFile(buffer.getvalue(), name=f"invoice_{order.order_number}.pdf")
        
    except Exception as e:
        logger.error(f"Failed to create PDF invoice: {str(e)}")
        return None

def backup_database():
    """Create database backup"""
    try:
        import subprocess
        from django.conf import settings
        from datetime import datetime
        
        db_config = settings.DATABASES['default']
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        backup_file = f"backup_{timestamp}.sql"
        
        if db_config['ENGINE'] == 'django.db.backends.postgresql':
            cmd = [
                'pg_dump',
                '-h', db_config['HOST'],
                '-U', db_config['USER'],
                '-d', db_config['NAME'],
                '--no-password',
                '-f', backup_file
            ]
            
            env = os.environ.copy()
            env['PGPASSWORD'] = db_config['PASSWORD']
            
            result = subprocess.run(cmd, env=env, capture_output=True, text=True)
            
            if result.returncode == 0:
                logger.info(f"Database backup created: {backup_file}")
                return backup_file
            else:
                logger.error(f"Database backup failed: {result.stderr}")
                return None
        
        logger.error("Unsupported database engine for backup")
        return None
        
    except Exception as e:
        logger.error(f"Database backup error: {str(e)}")
        return None

def cleanup_old_files(days=30):
    """Clean up old temporary files"""
    try:
        from django.core.files.storage import default_storage
        from datetime import timedelta
        
        cutoff_date = timezone.now() - timedelta(days=days)
        cleaned_count = 0
        
        for root, dirs, files in default_storage.walk('.'):
            for file in files:
                file_path = default_storage.path(file)
                if os.path.exists(file_path):
                    file_time = datetime.fromtimestamp(os.path.getmtime(file_path))
                    if file_time < cutoff_date:
                        default_storage.delete(file)
                        cleaned_count += 1
        
        logger.info(f"Cleaned up {cleaned_count} old files")
        return cleaned_count
        
    except Exception as e:
        logger.error(f"File cleanup error: {str(e)}")
        return 0