from django.contrib.auth.models import AbstractUser, Group, Permission
from django.db import models
from django.utils.translation import gettext_lazy as _
from django.core.validators import RegexValidator, MinValueValidator, MaxValueValidator
from django.utils import timezone
from django.core.files.base import ContentFile
from decimal import Decimal
import uuid
from io import BytesIO

# ==============================================================================
# USER MODELS - Enhanced with Additional Features
# ==============================================================================

class User(AbstractUser):
    """
    مدل کاربر سفارشی با قابلیت‌های کامل
    """
    USER_TYPE_CHOICES = [
        ('superuser', _('SuperUser')),
        ('seller', _('Seller')),
        ('customer', _('Customer')),
        ('warehouse_staff', _('Warehouse Staff')),  # اضافه شده
    ]
    
    GENDER_CHOICES = [
        ('male', _('Male')),
        ('female', _('Female')),
        ('other', _('Other')),
    ]
    
    # Basic Information
    user_type = models.CharField(_('User Type'), max_length=20, choices=USER_TYPE_CHOICES, default='customer')
    email = models.EmailField(_('Email'), unique=True)
    phone_number = models.CharField(_('Phone Number'), max_length=15, unique=True, null=True, blank=True)
    national_code = models.CharField(_('National Code'), max_length=10, unique=True, null=True, blank=True)
    birth_date = models.DateField(_('Birth Date'), null=True, blank=True)
    gender = models.CharField(_('Gender'), max_length=10, choices=GENDER_CHOICES, null=True, blank=True)
    avatar = models.ImageField(_('Profile Image'), upload_to='avatars/', null=True, blank=True)
    groups = models.ManyToManyField(
    Group,
    related_name="shop_user_groups",
    blank=True
    )
    user_permissions = models.ManyToManyField(
    Permission,
    related_name="shop_user_permissions",
    blank=True
    )

    
    # Verification
    email_verified = models.BooleanField(_('Email Verified'), default=False)
    phone_verified = models.BooleanField(_('Phone Verified'), default=False)
    is_verified = models.BooleanField(_('Verified'), default=False)
    is_active_seller = models.BooleanField(_('Active Seller'), default=False)
    
    # Two Factor Authentication
    two_factor_enabled = models.BooleanField(_('Two Factor Enabled'), default=False)
    two_factor_secret = models.CharField(_('2FA Secret'), max_length=32, null=True, blank=True)
    
    # Social Links
    website = models.URLField(_('Website'), blank=True)
    bio = models.TextField(_('Bio'), max_length=500, blank=True)
    
    # Location
    location = models.CharField(_('Location'), max_length=100, blank=True)
    
    created_at = models.DateTimeField(_('Created At'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Updated At'), auto_now=True)
    
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']
    
    class Meta:
        verbose_name = _('User')
        verbose_name_plural = _('Users')
        ordering = ['-date_joined']
        indexes = [
            models.Index(fields=['email']),
            models.Index(fields=['phone_number']),
            models.Index(fields=['user_type']),
            models.Index(fields=['is_active_seller']),
        ]
    
    def __str__(self):
        return f"{self.username} ({self.email})"

class OTP(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="otps")
    otp = models.CharField(_("otp"), max_length=10)
    is_verified = models.BooleanField(_("Is Verified"),default=False)

class UserProfile(models.Model):
    """
    پروفایل تکمیلی کاربر
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    company = models.CharField(_('Company'), max_length=100, blank=True)
    job_title = models.CharField(_('Job Title'), max_length=100, blank=True)
    
    # Social Media
    social_twitter = models.URLField(_('Twitter'), blank=True)
    social_linkedin = models.URLField(_('LinkedIn'), blank=True)
    social_instagram = models.URLField(_('Instagram'), blank=True)
    social_facebook = models.URLField(_('Facebook'), blank=True)
    social_telegram = models.URLField(_('Telegram'), blank=True)
    
    # Notification Preferences
    notification_email = models.BooleanField(_('Email Notifications'), default=True)
    notification_sms = models.BooleanField(_('SMS Notifications'), default=False)
    notification_push = models.BooleanField(_('Push Notifications'), default=True)
    
    # Preferences
    language = models.CharField(_('Language'), max_length=10, default='fa')
    timezone = models.CharField(_('Timezone'), max_length=50, default='Asia/Tehran')
    currency = models.CharField(_('Currency'), max_length=3, default='IRR')
    
    # Privacy
    profile_public = models.BooleanField(_('Public Profile'), default=True)
    show_email = models.BooleanField(_('Show Email'), default=False)
    show_phone = models.BooleanField(_('Show Phone'), default=False)
    
    class Meta:
        verbose_name = _('User Profile')
        verbose_name_plural = _('User Profiles')
    
    def __str__(self):
        return f"Profile of {self.user.username}"

class Address(models.Model):
    """
    آدرس کاربران با پشتیبانی کامل
    """
    TYPE_CHOICES = [
        ('home', _('Home')),
        ('work', _('Work')),
        ('other', _('Other')),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='addresses')
    title = models.CharField(_('Title'), max_length=100)  # Example: Home, Office
    address_type = models.CharField(_('Address Type'), max_length=20, choices=TYPE_CHOICES, default='home')
    
    # Personal Information
    first_name = models.CharField(_('First Name'), max_length=100)
    last_name = models.CharField(_('Last Name'), max_length=100)
    company_name = models.CharField(_('Company Name'), max_length=200, blank=True)
    
    # Contact
    phone = models.CharField(_('Phone'), max_length=15)
    email = models.EmailField(_('Email'), blank=True)
    
    # Address Details
    province = models.CharField(_('Province'), max_length=100)
    city = models.CharField(_('City'), max_length=100)
    postal_code = models.CharField(_('Postal Code'), max_length=10)
    address = models.TextField(_('Full Address'))
    
    # Location Coordinates
    latitude = models.DecimalField(_('Latitude'), max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(_('Longitude'), max_digits=9, decimal_places=6, null=True, blank=True)
    
    # Additional Information
    building_number = models.CharField(_('Building Number'), max_length=20, blank=True)
    unit_number = models.CharField(_('Unit Number'), max_length=20, blank=True)
    landmark = models.CharField(_('Landmark'), max_length=200, blank=True)
    
    is_default = models.BooleanField(_('Default Address'), default=False)
    is_active = models.BooleanField(_('Active'), default=True)
    
    created_at = models.DateTimeField(_('Created At'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Updated At'), auto_now=True)
    
    class Meta:
        verbose_name = _('Address')
        verbose_name_plural = _('Addresses')
        ordering = ['-is_default', '-created_at']
    
    def __str__(self):
        return f"{self.title} - {self.user.username}"

# ==============================================================================
# SELLER MODELS - Enhanced Company and Individual Support
# ==============================================================================

class SellerProfile(models.Model):
    """
    پروفایل فروشنده با قابلیت‌های کامل
    """
    SELLER_TYPE_CHOICES = [
        ('individual', _('Individual')),
        ('company', _('Company')),
    ]
    
    STATUS_CHOICES = [
        ('pending', _('Pending Verification')),
        ('verified', _('Verified')),
        ('rejected', _('Rejected')),
        ('suspended', _('Suspended')),
        ('under_review', _('Under Review')),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='seller_profile')
    seller_type = models.CharField(_('Seller Type'), max_length=20, choices=SELLER_TYPE_CHOICES)
    status = models.CharField(_('Status'), max_length=20, choices=STATUS_CHOICES, default='pending')
    seller_code = models.CharField(_('Seller Code'), max_length=20, unique=True, editable=False)
    
    # Business Information
    business_name = models.CharField(_('Business Name'), max_length=200)
    business_description = models.TextField(_('Business Description'), max_length=1000)
    business_license = models.CharField(_('Business License'), max_length=50, blank=True)
    
    # Individual Information
    first_name = models.CharField(_('First Name'), max_length=100, null=True, blank=True)
    last_name = models.CharField(_('Last Name'), max_length=100, null=True, blank=True)
    father_name = models.CharField(_('Father Name'), max_length=100, null=True, blank=True)
    
    # Company Information
    company_name = models.CharField(_('Company Name'), max_length=200, null=True, blank=True)
    company_registration_number = models.CharField(_('Company Registration Number'), max_length=50, null=True, blank=True)
    economic_code = models.CharField(_('Economic Code'), max_length=20, null=True, blank=True)
    national_id = models.CharField(_('National ID'), max_length=20, null=True, blank=True)
    
    # Contact Information
    address = models.TextField(_('Address'))
    city = models.CharField(_('City'), max_length=100)
    province = models.CharField(_('Province'), max_length=100)
    postal_code = models.CharField(_('Postal Code'), max_length=10)
    phone = models.CharField(_('Phone'), max_length=15)
    mobile = models.CharField(_('Mobile'), max_length=15)
    email = models.EmailField(_('Business Email'))
    website = models.URLField(_('Website'), blank=True)
    
    # Bank Information
    bank_name = models.CharField(_('Bank Name'), max_length=100)
    account_number = models.CharField(_('Account Number'), max_length=20)
    sheba_number = models.CharField(_('Sheba Number'), max_length=26)
    card_number = models.CharField(_('Card Number'), max_length=16)
    
    # Documents
    national_card_image = models.ImageField(_('National Card Image'), upload_to='documents/national_cards/', null=True, blank=True)
    birth_certificate_image = models.ImageField(_('Birth Certificate Image'), upload_to='documents/birth_certificates/', null=True, blank=True)
    company_registration_image = models.ImageField(_('Company Registration Image'), upload_to='documents/company_registrations/', null=True, blank=True)
    economic_certificate_image = models.ImageField(_('Economic Certificate Image'), upload_to='documents/economic_certificates/', null=True, blank=True)
    signature_image = models.ImageField(_('Signature Image'), upload_to='documents/signatures/', null=True, blank=True)
    business_license_image = models.ImageField(_('Business License Image'), upload_to='documents/business_licenses/', null=True, blank=True)
    
    # Customer Access
    can_view_customers = models.BooleanField(_('Can View Customers'), default=True)
    can_contact_customers = models.BooleanField(_('Can Contact Customers'), default=True)
    can_export_customers = models.BooleanField(_('Can Export Customers'), default=False)
    customer_access_level = models.IntegerField(_('Customer Access Level'), default=1, 
                                               help_text=_('1: Basic info, 2: Detailed info, 3: Full access'))
    
    # Financial Settings
    commission_rate = models.DecimalField(_('Commission Rate'), max_digits=5, decimal_places=2, default=5.00)
    payment_terms = models.CharField(_('Payment Terms'), max_length=100, default='NET 30')
    credit_limit = models.DecimalField(_('Credit Limit'), max_digits=12, decimal_places=0, default=0)
    
    # Shipping Settings
    shipping_methods = models.JSONField(_('Shipping Methods'), default=dict, blank=True)
    free_shipping_threshold = models.DecimalField(_('Free Shipping Threshold'), max_digits=12, decimal_places=0, null=True, blank=True)
    
    # Store Settings
    store_name = models.CharField(_('Store Name'), max_length=200, blank=True)
    store_description = models.TextField(_('Store Description'), max_length=1000, blank=True)
    store_logo = models.ImageField(_('Store Logo'), upload_to='store_logos/', null=True, blank=True)
    store_banner = models.ImageField(_('Store Banner'), upload_to='store_banners/', null=True, blank=True)
    
    # Performance Metrics
    total_sales = models.DecimalField(_('Total Sales'), max_digits=15, decimal_places=0, default=0)
    total_orders = models.PositiveIntegerField(_('Total Orders'), default=0)
    average_rating = models.DecimalField(_('Average Rating'), max_digits=3, decimal_places=2, default=0)
    response_time = models.IntegerField(_('Average Response Time (hours)'), default=24)
    
    # Verification Details
    verified_at = models.DateTimeField(_('Verified At'), null=True, blank=True)
    verified_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='verified_sellers')
    rejection_reason = models.TextField(_('Rejection Reason'), blank=True)
    
    created_at = models.DateTimeField(_('Created At'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Updated At'), auto_now=True)
    
    class Meta:
        verbose_name = _('Seller Profile')
        verbose_name_plural = _('Seller Profiles')
        indexes = [
            models.Index(fields=['status']),
            models.Index(fields=['seller_type']),
            models.Index(fields=['verified_at']),
        ]
    
    def save(self, *args, **kwargs):
        if not self.seller_code:
            self.seller_code = f"SELLER-{uuid.uuid4().hex[:8].upper()}"
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.business_name} ({self.seller_code})"

# ==============================================================================
# WAREHOUSE MODELS - NEW SECTION FOR INVENTORY MANAGEMENT
# ==============================================================================

class Warehouse(models.Model):
    """
    مدل انبار - قلب سیستم انبارداری
    """
    WAREHOUSE_TYPES = [
        ('main', _('Main Warehouse')),
        ('branch', _('Branch Warehouse')),
        ('virtual', _('Virtual Warehouse')),
        ('dropshipping', _('Dropshipping')),
        ('consignment', _('Consignment')),
    ]
    
    STATUS_CHOICES = [
        ('active', _('Active')),
        ('inactive', _('Inactive')),
        ('maintenance', _('Under Maintenance')),
        ('closed', _('Closed')),
    ]
    
    name = models.CharField(_('Warehouse Name'), max_length=100)
    code = models.CharField(_('Warehouse Code'), max_length=20, unique=True)
    warehouse_type = models.CharField(_('Warehouse Type'), max_length=20, choices=WAREHOUSE_TYPES, default='main')
    
    # Location Information
    address = models.TextField(_('Address'))
    city = models.CharField(_('City'), max_length=100)
    province = models.CharField(_('Province'), max_length=100)
    postal_code = models.CharField(_('Postal Code'), max_length=10)
    country = models.CharField(_('Country'), max_length=100, default='Iran')
    
    # Contact Information
    phone = models.CharField(_('Phone'), max_length=20)
    email = models.EmailField(_('Email'), null=True, blank=True)
    manager_name = models.CharField(_('Manager Name'), max_length=100, null=True, blank=True)
    manager_phone = models.CharField(_('Manager Phone'), max_length=20, null=True, blank=True)
    
    # Warehouse Details
    total_area = models.DecimalField(_('Total Area (m²)'), max_digits=10, decimal_places=2, null=True, blank=True)
    storage_area = models.DecimalField(_('Storage Area (m²)'), max_digits=10, decimal_places=2, null=True, blank=True)
    temperature_controlled = models.BooleanField(_('Temperature Controlled'), default=False)
    has_security = models.BooleanField(_('Has Security System'), default=True)
    
    # Operating Hours
    working_hours = models.JSONField(_('Working Hours'), default=dict, blank=True)
    
    # Status
    status = models.CharField(_('Status'), max_length=20, choices=STATUS_CHOICES, default='active')
    
    # Priority
    priority = models.IntegerField(_('Priority'), default=1, help_text=_('Lower number = higher priority'))
    
    # Seller Access
    sellers = models.ManyToManyField(SellerProfile, blank=True, related_name='warehouses')
    
    created_at = models.DateTimeField(_('Created At'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Updated At'), auto_now=True)
    
    class Meta:
        verbose_name = _('Warehouse')
        verbose_name_plural = _('Warehouses')
        ordering = ['priority', 'name']
        indexes = [
            models.Index(fields=['code']),
            models.Index(fields=['status']),
            models.Index(fields=['warehouse_type']),
        ]
    
    def __str__(self):
        return f"{self.name} ({self.code})"

class StorageLocation(models.Model):
    """
    موقعیت‌های ذخیره‌سازی در انبار
    """
    LOCATION_TYPES = [
        ('shelf', _('Shelf')),
        ('rack', _('Rack')),
        ('bin', _('Bin')),
        ('pallet', _('Pallet')),
        ('floor', _('Floor')),
        ('cold_room', _('Cold Room')),
        ('freezer', _('Freezer')),
        ('secure', _('Secure Storage')),
    ]
    
    warehouse = models.ForeignKey(Warehouse, on_delete=models.CASCADE, related_name='storage_locations')
    code = models.CharField(_('Location Code'), max_length=50)
    name = models.CharField(_('Location Name'), max_length=100)
    location_type = models.CharField(_('Location Type'), max_length=20, choices=LOCATION_TYPES, default='shelf')
    
    # Location Details
    zone = models.CharField(_('Zone'), max_length=20, null=True, blank=True)
    aisle = models.CharField(_('Aisle'), max_length=10, null=True, blank=True)
    bay = models.CharField(_('Bay'), max_length=10, null=True, blank=True)
    level = models.CharField(_('Level'), max_length=10, null=True, blank=True)
    position = models.CharField(_('Position'), max_length=10, null=True, blank=True)
    
    # Capacity
    max_weight = models.DecimalField(_('Max Weight (kg)'), max_digits=10, decimal_places=2, null=True, blank=True)
    max_volume = models.DecimalField(_('Max Volume (m³)'), max_digits=10, decimal_places=2, null=True, blank=True)
    current_weight = models.DecimalField(_('Current Weight (kg)'), max_digits=10, decimal_places=2, default=0)
    current_volume = models.DecimalField(_('Current Volume (m³)'), max_digits=10, decimal_places=2, default=0)
    
    # Special Requirements
    temperature_min = models.DecimalField(_('Min Temperature (°C)'), max_digits=5, decimal_places=2, null=True, blank=True)
    temperature_max = models.DecimalField(_('Max Temperature (°C)'), max_digits=5, decimal_places=2, null=True, blank=True)
    humidity_min = models.DecimalField(_('Min Humidity (%)'), max_digits=5, decimal_places=2, null=True, blank=True)
    humidity_max = models.DecimalField(_('Max Humidity (%)'), max_digits=5, decimal_places=2, null=True, blank=True)
    
    # Status
    is_active = models.BooleanField(_('Active'), default=True)
    is_reserved = models.BooleanField(_('Reserved'), default=False)
    
    # Priority
    priority = models.IntegerField(_('Priority'), default=1)
    
    created_at = models.DateTimeField(_('Created At'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Updated At'), auto_now=True)
    
    class Meta:
        verbose_name = _('Storage Location')
        verbose_name_plural = _('Storage Locations')
        unique_together = ['warehouse', 'code']
        ordering = ['zone', 'aisle', 'bay', 'level', 'position']
        indexes = [
            models.Index(fields=['warehouse', 'location_type']),
            models.Index(fields=['is_active']),
            models.Index(fields=['priority']),
        ]
    
    def __str__(self):
        return f"{self.warehouse.code} - {self.code}"
    
    def get_full_location_path(self):
        """Get full location path"""
        parts = [self.warehouse.code]
        if self.zone:
            parts.append(f"Zone {self.zone}")
        if self.aisle:
            parts.append(f"Aisle {self.aisle}")
        if self.bay:
            parts.append(f"Bay {self.bay}")
        if self.level:
            parts.append(f"Level {self.level}")
        if self.position:
            parts.append(f"Pos {self.position}")
        return " - ".join(parts)
    
    def get_capacity_usage_percentage(self):
        """Get capacity usage percentage"""
        if self.max_weight:
            return min((self.current_weight / self.max_weight) * 100, 100)
        return 0

# ==============================================================================
# CATEGORY MODELS - Enhanced with Multi-level Support
# ==============================================================================

class Category(models.Model):
    """
    دسته‌بندی‌های محصولات با قابلیت‌های کامل
    """
    name = models.CharField(_('Name'), max_length=100)
    slug = models.SlugField(_('Slug'), max_length=100, unique=True, allow_unicode=True)
    description = models.TextField(_('Description'), null=True, blank=True)
    image = models.ImageField(_('Image'), upload_to='categories/', null=True, blank=True)
    icon = models.CharField(_('Icon'), max_length=50, blank=True)  # Font Awesome icon class
    banner = models.ImageField(_('Banner'), upload_to='category_banners/', null=True, blank=True)
    
    # Hierarchy
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, related_name='children')
    level = models.PositiveIntegerField(_('Level'), default=0)
    
    # Display Settings
    is_active = models.BooleanField(_('Is Active'), default=True)
    is_featured = models.BooleanField(_('Is Featured'), default=False)
    sort_order = models.IntegerField(_('Sort Order'), default=0)
    show_in_menu = models.BooleanField(_('Show in Menu'), default=True)
    show_in_home = models.BooleanField(_('Show in Home'), default=False)
    
    # SEO
    meta_title = models.CharField(_('Meta Title'), max_length=200, blank=True)
    meta_description = models.CharField(_('Meta Description'), max_length=300, blank=True)
    meta_keywords = models.CharField(_('Meta Keywords'), max_length=500, blank=True)
    
    # Statistics
    product_count = models.PositiveIntegerField(_('Product Count'), default=0)
    
    created_at = models.DateTimeField(_('Created At'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Updated At'), auto_now=True)
    
    class Meta:
        verbose_name = _('Category')
        verbose_name_plural = _('Categories')
        ordering = ['sort_order', 'name']
        unique_together = ['name', 'parent']
        indexes = [
            models.Index(fields=['parent']),
            models.Index(fields=['is_active']),
            models.Index(fields=['sort_order']),
        ]
    
    def __str__(self):
        return self.name
    
    def get_full_path(self):
        """Get full category path"""
        if self.parent:
            return f"{self.parent.get_full_path()} -> {self.name}"
        return self.name
    
    def get_children_recursive(self):
        """Get all children recursively"""
        children = list(self.children.all())
        for child in self.children.all():
            children.extend(child.get_children_recursive())
        return children
    
    def save(self, *args, **kwargs):
        if self.parent:
            self.level = self.parent.level + 1
        else:
            self.level = 0
        super().save(*args, **kwargs)

class Brand(models.Model):
    """
    مدل برند محصولات
    """
    name = models.CharField(_('Name'), max_length=100, unique=True)
    slug = models.SlugField(_('Slug'), unique=True, allow_unicode=True)
    description = models.TextField(_('Description'), blank=True)
    logo = models.ImageField(_('Logo'), upload_to='brands/', null=True, blank=True)
    banner = models.ImageField(_('Banner'), upload_to='brand_banners/', null=True, blank=True)
    website = models.URLField(_('Website'), blank=True)
    
    # Social Media
    social_instagram = models.URLField(_('Instagram'), blank=True)
    social_twitter = models.URLField(_('Twitter'), blank=True)
    social_facebook = models.URLField(_('Facebook'), blank=True)
    
    is_active = models.BooleanField(_('Active'), default=True)
    is_featured = models.BooleanField(_('Featured'), default=False)
    sort_order = models.PositiveIntegerField(_('Sort Order'), default=0)
    
    # SEO
    meta_title = models.CharField(_('Meta Title'), max_length=200, blank=True)
    meta_description = models.CharField(_('Meta Description'), max_length=300, blank=True)
    
    created_at = models.DateTimeField(_('Created At'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Updated At'), auto_now=True)
    
    class Meta:
        verbose_name = _('Brand')
        verbose_name_plural = _('Brands')
        ordering = ['sort_order', 'name']
    
    def __str__(self):
        return self.name

# ==============================================================================
# PRODUCT MODELS - Enhanced with Variants and Attributes and Inventory
# ==============================================================================

class Product(models.Model):
    """
    مدل اصلی محصول با تمام ویژگی‌های پیشرفته و انبارداری
    """
    CONDITION_CHOICES = [
        ('new', _('New')),
        ('like_new', _('Like New')),
        ('good', _('Good')),
        ('fair', _('Fair')),
        ('poor', _('Poor')),
    ]
    
    STATUS_CHOICES = [
        ('draft', _('Draft')),
        ('active', _('Active')),
        ('inactive', _('Inactive')),
        ('out_of_stock', _('Out of Stock')),
        ('archived', _('Archived')),
    ]
    
    TYPE_CHOICES = [
        ('simple', _('Simple')),
        ('variable', _('Variable')),
        ('virtual', _('Virtual')),
        ('downloadable', _('Downloadable')),
    ]
    
    # Basic Information
    uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    title = models.CharField(_('Title'), max_length=200)
    slug = models.SlugField(_('Slug'), max_length=200, unique=True, allow_unicode=True)
    description = models.TextField(_('Description'))
    short_description = models.CharField(_('Short Description'), max_length=500)
    
    # SKU and Barcodes
    sku = models.CharField(_('SKU'), max_length=50, unique=True)
    barcode = models.CharField(_('Barcode'), max_length=50, blank=True)
    mpn = models.CharField(_('MPN'), max_length=50, blank=True)  # Manufacturer Part Number
    gtin = models.CharField(_('GTIN'), max_length=50, blank=True)  # Global Trade Item Number
    
    # Product Type
    product_type = models.CharField(_('Product Type'), max_length=20, choices=TYPE_CHOICES, default='simple')
    
    # Pricing
    price = models.DecimalField(_('Price'), max_digits=12, decimal_places=0)
    sale_price = models.DecimalField(_('Sale Price'), max_digits=12, decimal_places=0, null=True, blank=True)
    cost_price = models.DecimalField(_('Cost Price'), max_digits=12, decimal_places=0, null=True, blank=True)
    
    # Tax
    tax_class = models.CharField(_('Tax Class'), max_length=50, default='standard')
    tax_status = models.CharField(_('Tax Status'), max_length=20, default='taxable')
    
    # Enhanced Inventory Fields - بخشی که باید تغییر کند
    stock_quantity = models.PositiveIntegerField(_('Stock Quantity'), default=0)
    min_stock_level = models.PositiveIntegerField(_('Min Stock Level'), default=0)
    max_stock_level = models.PositiveIntegerField(_('Max Stock Level'), null=True, blank=True)
    reorder_point = models.PositiveIntegerField(_('Reorder Point'), default=0)
    reorder_quantity = models.PositiveIntegerField(_('Reorder Quantity'), default=0)
    track_inventory = models.BooleanField(_('Track Inventory'), default=True)
    allow_backorders = models.BooleanField(_('Allow Backorders'), default=False)
    stock_status = models.CharField(_('Stock Status'), max_length=20, 
                                   choices=[
                                       ('in_stock', _('In Stock')),
                                       ('out_of_stock', _('Out of Stock')),
                                       ('on_backorder', _('On Backorder')),
                                   ], default='in_stock')
    
    # Shipping
    weight = models.DecimalField(_('Weight'), max_digits=8, decimal_places=2, null=True, blank=True)
    length = models.DecimalField(_('Length'), max_digits=8, decimal_places=2, null=True, blank=True)
    width = models.DecimalField(_('Width'), max_digits=8, decimal_places=2, null=True, blank=True)
    height = models.DecimalField(_('Height'), max_digits=8, decimal_places=2, null=True, blank=True)
    shipping_class = models.CharField(_('Shipping Class'), max_length=50, default='standard')
    
    # Product Status
    condition = models.CharField(_('Condition'), max_length=20, choices=CONDITION_CHOICES, default='new')
    status = models.CharField(_('Status'), max_length=20, choices=STATUS_CHOICES, default='draft')
    is_featured = models.BooleanField(_('Is Featured'), default=False)
    is_digital = models.BooleanField(_('Is Digital'), default=False)
    is_virtual = models.BooleanField(_('Is Virtual'), default=False)
    
    # Relations
    seller = models.ForeignKey(SellerProfile, on_delete=models.CASCADE, related_name='products')
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name='products')
    brand = models.ForeignKey(Brand, on_delete=models.SET_NULL, null=True, blank=True, related_name='products')
    
    # Additional Information
    warranty = models.CharField(_('Warranty'), max_length=200, blank=True)
    origin = models.CharField(_('Origin'), max_length=100, blank=True)
    material = models.CharField(_('Material'), max_length=100, blank=True)
    color = models.CharField(_('Color'), max_length=50, blank=True)
    size = models.CharField(_('Size'), max_length=50, blank=True)
    
    # SEO
    meta_title = models.CharField(_('Meta Title'), max_length=200, null=True, blank=True)
    meta_description = models.CharField(_('Meta Description'), max_length=300, null=True, blank=True)
    meta_keywords = models.CharField(_('Meta Keywords'), max_length=500, null=True, blank=True)
    
    # Time Tracking
    created_at = models.DateTimeField(_('Created At'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Updated At'), auto_now=True)
    published_at = models.DateTimeField(_('Published At'), null=True, blank=True)
    
    class Meta:
        verbose_name = _('Product')
        verbose_name_plural = _('Products')
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['title']),
            models.Index(fields=['sku']),
            models.Index(fields=['status']),
            models.Index(fields=['is_featured']),
            models.Index(fields=['seller']),
            models.Index(fields=['category']),
            models.Index(fields=['price']),
            models.Index(fields=['created_at']),
            models.Index(fields=['stock_status']),
        ]
    
    def __str__(self):
        return self.title
    
    def get_final_price(self):
        """Get final price after discount"""
        if self.sale_price and self.sale_price < self.price:
            return self.sale_price
        return self.price
    
    def get_discount_percentage(self):
        """Calculate discount percentage"""
        if self.sale_price and self.sale_price < self.price:
            return int(((self.price - self.sale_price) / self.price) * 100)
        return 0
    
    def is_in_stock(self):
        """Check if product is in stock"""
        if not self.track_inventory:
            return True
        return self.stock_quantity > 0 or self.allow_backorders
    
    def get_main_image(self):
        """Get main product image"""
        main_image = self.images.filter(is_main=True).first()
        if main_image:
            return main_image.image
        return self.images.first().image if self.images.exists() else None
    
    def update_stock_status(self):
        """Update stock status based on quantity"""
        if not self.track_inventory:
            self.stock_status = 'in_stock'
        elif self.stock_quantity <= 0:
            if self.allow_backorders:
                self.stock_status = 'on_backorder'
            else:
                self.stock_status = 'out_of_stock'
        else:
            self.stock_status = 'in_stock'
        self.save(update_fields=['stock_status'])
    
    def needs_reorder(self):
        """Check if product needs to be reordered"""
        return self.track_inventory and self.stock_quantity <= self.reorder_point

class ProductImage(models.Model):
    """
    تصاویر محصولات با قابلیت‌های کامل
    """
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(_('Image'), upload_to='products/')
    alt_text = models.CharField(_('Alt Text'), max_length=200, null=True, blank=True)
    title = models.CharField(_('Title'), max_length=200, null=True, blank=True)
    is_main = models.BooleanField(_('Is Main'), default=False)
    sort_order = models.IntegerField(_('Sort Order'), default=0)
    
    # Image Metadata
    file_size = models.PositiveIntegerField(_('File Size'), null=True, blank=True)
    width = models.PositiveIntegerField(_('Width'), null=True, blank=True)
    height = models.PositiveIntegerField(_('Height'), null=True, blank=True)
    
    created_at = models.DateTimeField(_('Created At'), auto_now_add=True)
    
    class Meta:
        verbose_name = _('Product Image')
        verbose_name_plural = _('Product Images')
        ordering = ['sort_order']
        unique_together = ['product', 'sort_order']
    
    def __str__(self):
        return f"Image of {self.product.title}"

class ProductVariant(models.Model):
    """
    گونه‌های محصول (سایز، رنگ و...)
    """
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='variants')
    name = models.CharField(_('Variant Name'), max_length=100)
    sku = models.CharField(_('Variant SKU'), max_length=50, unique=True)
    
    # Pricing
    price = models.DecimalField(_('Price'), max_digits=12, decimal_places=0, null=True, blank=True)
    sale_price = models.DecimalField(_('Sale Price'), max_digits=12, decimal_places=0, null=True, blank=True)
    
    # Enhanced Inventory Fields
    stock_quantity = models.PositiveIntegerField(_('Stock Quantity'), default=0)
    min_stock_level = models.PositiveIntegerField(_('Min Stock Level'), default=0)
    max_stock_level = models.PositiveIntegerField(_('Max Stock Level'), null=True, blank=True)
    reorder_point = models.PositiveIntegerField(_('Reorder Point'), default=0)
    reorder_quantity = models.PositiveIntegerField(_('Reorder Quantity'), default=0)
    track_inventory = models.BooleanField(_('Track Inventory'), default=True)
    allow_backorders = models.BooleanField(_('Allow Backorders'), default=False)
    
    # Variant Attributes
    color = models.CharField(_('Color'), max_length=50, blank=True)
    size = models.CharField(_('Size'), max_length=50, blank=True)
    material = models.CharField(_('Material'), max_length=100, blank=True)
    weight = models.DecimalField(_('Weight'), max_digits=8, decimal_places=2, null=True, blank=True)
    
    # Image
    image = models.ImageField(_('Variant Image'), upload_to='variants/', null=True, blank=True)
    
    is_active = models.BooleanField(_('Active'), default=True)
    sort_order = models.IntegerField(_('Sort Order'), default=0)
    
    created_at = models.DateTimeField(_('Created At'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Updated At'), auto_now=True)
    
    class Meta:
        verbose_name = _('Product Variant')
        verbose_name_plural = _('Product Variants')
        unique_together = ['product', 'sku']
        ordering = ['sort_order']
    
    def __str__(self):
        return f"{self.product.title} - {self.name}"
    
    def get_final_price(self):
        """Get final price for this variant"""
        if self.price:
            final_price = self.price
            if self.sale_price and self.sale_price < self.price:
                final_price = self.sale_price
            return final_price
        return self.product.get_final_price()
    
    def is_in_stock(self):
        """Check if variant is in stock"""
        if not self.track_inventory:
            return True
        return self.stock_quantity > 0 or self.allow_backorders

class ProductAttribute(models.Model):
    """
    ویژگی‌های محصولات
    """
    ATTRIBUTE_TYPES = [
        ('text', _('Text')),
        ('number', _('Number')),
        ('boolean', _('Boolean')),
        ('choice', _('Choice')),
        ('date', _('Date')),
        ('color', _('Color')),
        ('image', _('Image')),
    ]
    
    name = models.CharField(_('Attribute Name'), max_length=100)
    slug = models.SlugField(_('Slug'), unique=True, allow_unicode=True)
    attribute_type = models.CharField(_('Attribute Type'), max_length=20, choices=ATTRIBUTE_TYPES, default='text')
    is_required = models.BooleanField(_('Required'), default=False)
    is_filterable = models.BooleanField(_('Filterable'), default=False)
    is_searchable = models.BooleanField(_('Searchable'), default=True)
    sort_order = models.PositiveIntegerField(_('Sort Order'), default=0)
    
    # Validation
    min_value = models.DecimalField(_('Min Value'), max_digits=10, decimal_places=2, null=True, blank=True)
    max_value = models.DecimalField(_('Max Value'), max_digits=10, decimal_places=2, null=True, blank=True)
    
    created_at = models.DateTimeField(_('Created At'), auto_now_add=True)
    
    class Meta:
        verbose_name = _('Product Attribute')
        verbose_name_plural = _('Product Attributes')
        ordering = ['sort_order', 'name']
    
    def __str__(self):
        return self.name

class ProductAttributeValue(models.Model):
    """
    مقادیر ویژگی‌های محصولات
    """
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='attribute_values')
    attribute = models.ForeignKey(ProductAttribute, on_delete=models.CASCADE, related_name='values')
    value = models.TextField(_('Value'))
    value_number = models.DecimalField(_('Numeric Value'), max_digits=10, decimal_places=2, null=True, blank=True)
    value_boolean = models.BooleanField(_('Boolean Value'), default=False)
    value_date = models.DateTimeField(_('Date Value'), null=True, blank=True)
    value_image = models.ImageField(_('Image Value'), upload_to='attribute_images/', null=True, blank=True)
    
    created_at = models.DateTimeField(_('Created At'), auto_now_add=True)
    
    class Meta:
        verbose_name = _('Product Attribute Value')
        verbose_name_plural = _('Product Attribute Values')
        unique_together = ['product', 'attribute']
    
    def __str__(self):
        return f"{self.product.title} - {self.attribute.name}: {self.value}"

class ProductTag(models.Model):
    """
    برچسب‌های محصولات
    """
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='product_tags')
    tag = models.ForeignKey('Tag', on_delete=models.CASCADE, related_name='product_tags')
    created_at = models.DateTimeField(_('Created At'), auto_now_add=True)
    
    class Meta:
        verbose_name = _('Product Tag')
        verbose_name_plural = _('Product Tags')
        unique_together = ['product', 'tag']
    
    def __str__(self):
        return f"{self.product.title} - {self.tag.name}"

class Tag(models.Model):
    """
    برچسب‌ها
    """
    name = models.CharField(_('Name'), max_length=50, unique=True)
    slug = models.SlugField(_('Slug'), unique=True, allow_unicode=True)
    description = models.TextField(_('Description'), blank=True)
    color = models.CharField(_('Color'), max_length=7, default='#007bff')  # hex color
    is_active = models.BooleanField(_('Active'), default=True)
    
    created_at = models.DateTimeField(_('Created At'), auto_now_add=True)
    
    class Meta:
        verbose_name = _('Tag')
        verbose_name_plural = _('Tags')
        ordering = ['name']
    
    def __str__(self):
        return self.name

# ==============================================================================
# INVENTORY MODELS - NEW SECTION FOR COMPLETE INVENTORY MANAGEMENT
# ==============================================================================

class Inventory(models.Model):
    """
    مدل اصلی موجودی - قلب سیستم انبارداری
    """
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='inventory_items')
    variant = models.ForeignKey(ProductVariant, on_delete=models.CASCADE, null=True, blank=True)
    warehouse = models.ForeignKey(Warehouse, on_delete=models.CASCADE, related_name='inventory_items')
    storage_location = models.ForeignKey(StorageLocation, on_delete=models.SET_NULL, null=True, blank=True)
    
    # Stock Information
    quantity_on_hand = models.PositiveIntegerField(_('Quantity on Hand'), default=0)
    quantity_reserved = models.PositiveIntegerField(_('Quantity Reserved'), default=0)
    quantity_available = models.PositiveIntegerField(_('Quantity Available'), default=0)
    quantity_on_order = models.PositiveIntegerField(_('Quantity on Order'), default=0)
    
    # Batch/Lot Information
    batch_number = models.CharField(_('Batch Number'), max_length=50, null=True, blank=True)
    lot_number = models.CharField(_('Lot Number'), max_length=50, null=True, blank=True)
    serial_number = models.CharField(_('Serial Number'), max_length=100, null=True, blank=True)
    
    # Date Information
    manufacture_date = models.DateField(_('Manufacture Date'), null=True, blank=True)
    expiry_date = models.DateField(_('Expiry Date'), null=True, blank=True)
    received_date = models.DateTimeField(_('Received Date'), null=True, blank=True)
    
    # Cost Information
    unit_cost = models.DecimalField(_('Unit Cost'), max_digits=12, decimal_places=0, null=True, blank=True)
    total_cost = models.DecimalField(_('Total Cost'), max_digits=15, decimal_places=0, null=True, blank=True)
    
    # Quality Control
    quality_status = models.CharField(_('Quality Status'), max_length=20, 
                                    choices=[
                                        ('pending', _('Pending')),
                                        ('approved', _('Approved')),
                                        ('quarantine', _('Quarantine')),
                                        ('rejected', _('Rejected')),
                                    ], default='pending')
    
    inspection_date = models.DateTimeField(_('Inspection Date'), null=True, blank=True)
    inspected_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='inspected_items')
    
    # Additional Information
    notes = models.TextField(_('Notes'), blank=True)
    
    # Status
    is_active = models.BooleanField(_('Active'), default=True)
    
    created_at = models.DateTimeField(_('Created At'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Updated At'), auto_now=True)
    
    class Meta:
        verbose_name = _('Inventory')
        verbose_name_plural = _('Inventory Items')
        unique_together = ['product', 'variant', 'warehouse', 'batch_number', 'lot_number']
        indexes = [
            models.Index(fields=['product', 'warehouse']),
            models.Index(fields=['warehouse', 'storage_location']),
            models.Index(fields=['batch_number']),
            models.Index(fields=['lot_number']),
            models.Index(fields=['quality_status']),
            models.Index(fields=['expiry_date']),
        ]
    
    def __str__(self):
        product_info = self.product.title
        if self.variant:
            product_info += f" - {self.variant.name}"
        return f"{product_info} @ {self.warehouse.code}"
    
    def save(self, *args, **kwargs):
        # Update available quantity
        self.quantity_available = self.quantity_on_hand - self.quantity_reserved
        super().save(*args, **kwargs)
    
    def reserve_quantity(self, quantity):
        """Reserve quantity for orders"""
        if quantity <= self.quantity_available:
            self.quantity_reserved += quantity
            self.save()
            return True
        return False
    
    def release_reservation(self, quantity):
        """Release reserved quantity"""
        if quantity <= self.quantity_reserved:
            self.quantity_reserved -= quantity
            self.save()
            return True
        return False
    
    def deduct_quantity(self, quantity):
        """Deduct quantity after fulfillment"""
        if quantity <= self.quantity_available:
            self.quantity_on_hand -= quantity
            self.quantity_reserved -= min(quantity, self.quantity_reserved)
            self.save()
            return True
        return False
    
    def add_quantity(self, quantity, unit_cost=None):
        """Add quantity to inventory"""
        self.quantity_on_hand += quantity
        if unit_cost:
            # Calculate weighted average cost
            current_total = self.quantity_on_hand * self.unit_cost if self.unit_cost else 0
            new_total = quantity * unit_cost
            new_quantity = self.quantity_on_hand + quantity
            self.unit_cost = (current_total + new_total) / new_quantity
        self.save()
    
    def is_near_expiry(self, days_threshold=30):
        """Check if item is near expiry"""
        if self.expiry_date:
            days_until_expiry = (self.expiry_date - timezone.now().date()).days
            return days_until_expiry <= days_threshold
        return False

class StockMovement(models.Model):
    """
    مدل جابجایی موجودی - ثبت تمام ورود و خروج کالا
    """
    MOVEMENT_TYPES = [
        ('purchase_in', _('Purchase In')),
        ('sale_out', _('Sale Out')),
        ('return_in', _('Return In')),
        ('return_out', _('Return Out')),
        ('transfer_out', _('Transfer Out')),
        ('transfer_in', _('Transfer In')),
        ('adjustment_in', _('Adjustment In')),
        ('adjustment_out', _('Adjustment Out')),
        ('damage', _('Damage')),
        ('loss', _('Loss')),
        ('theft', _('Theft')),
        ('recall', _('Recall')),
        ('production_in', _('Production In')),
        ('production_out', _('Production Out')),
        ('sample_out', _('Sample Out')),
    ]
    
    inventory = models.ForeignKey(Inventory, on_delete=models.CASCADE, related_name='movements')
    movement_type = models.CharField(_('Movement Type'), max_length=20, choices=MOVEMENT_TYPES)
    
    # Quantity Information
    quantity = models.IntegerField(_('Quantity'))  # Positive for in, negative for out
    quantity_before = models.IntegerField(_('Quantity Before'))
    quantity_after = models.IntegerField(_('Quantity After'))
    
    # Reference Information
    reference_type = models.CharField(_('Reference Type'), max_length=50, null=True, blank=True)  # order, purchase, adjustment
    reference_id = models.PositiveIntegerField(_('Reference ID'), null=True, blank=True)
    reference_number = models.CharField(_('Reference Number'), max_length=100, null=True, blank=True)
    
    # Cost Information
    unit_cost = models.DecimalField(_('Unit Cost'), max_digits=12, decimal_places=0, null=True, blank=True)
    total_cost = models.DecimalField(_('Total Cost'), max_digits=15, decimal_places=0, null=True, blank=True)
    
    # Transfer Information
    from_warehouse = models.ForeignKey(Warehouse, on_delete=models.SET_NULL, null=True, blank=True, 
                                      related_name='outgoing_transfers')
    to_warehouse = models.ForeignKey(Warehouse, on_delete=models.SET_NULL, null=True, blank=True, 
                                    related_name='incoming_transfers')
    from_location = models.ForeignKey(StorageLocation, on_delete=models.SET_NULL, null=True, blank=True,
                                     related_name='outgoing_movements')
    to_location = models.ForeignKey(StorageLocation, on_delete=models.SET_NULL, null=True, blank=True,
                                   related_name='incoming_movements')
    
    # Quality Information
    quality_notes = models.TextField(_('Quality Notes'), null=True, blank=True)
    inspector_name = models.CharField(_('Inspector Name'), max_length=100, null=True, blank=True)
    
    # Notes and Reason
    notes = models.TextField(_('Notes'), null=True, blank=True)
    reason = models.TextField(_('Reason'), null=True, blank=True)
    
    # Approval
    approved_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, 
                                   related_name='approved_movements')
    approved_at = models.DateTimeField(_('Approved At'), null=True, blank=True)
    
    # Tracking
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='created_movements')
    created_at = models.DateTimeField(_('Created At'), auto_now_add=True)
    
    class Meta:
        verbose_name = _('Stock Movement')
        verbose_name_plural = _('Stock Movements')
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['inventory', 'movement_type']),
            models.Index(fields=['reference_type', 'reference_id']),
            models.Index(fields=['created_at']),
            models.Index(fields=['from_warehouse', 'to_warehouse']),
        ]
    
    def __str__(self):
        return f"{self.get_movement_type_display()}: {self.inventory} ({self.quantity})"
    
    def save(self, *args, **kwargs):
        if not self.quantity_before:
            self.quantity_before = self.inventory.quantity_on_hand
        
        self.quantity_after = self.quantity_before + self.quantity
        
        super().save(*args, **kwargs)
        
        # Update inventory
        self.inventory.quantity_on_hand = self.quantity_after
        self.inventory.save()

class StockAdjustment(models.Model):
    """
    مدل تعدیل موجودی - برای ثبت داکیومنت‌های رسمی تعدیل
    """
    ADJUSTMENT_TYPES = [
        ('cycle_count', _('Cycle Count')),
        ('physical_inventory', _('Physical Inventory')),
        ('damage', _('Damage')),
        ('loss', _('Loss')),
        ('theft', _('Theft')),
        ('expiry', _('Expiry')),
        ('quality_issue', _('Quality Issue')),
        ('system_correction', _('System Correction')),
    ]
    
    STATUS_CHOICES = [
        ('draft', _('Draft')),
        ('pending_approval', _('Pending Approval')),
        ('approved', _('Approved')),
        ('rejected', _('Rejected')),
        ('processed', _('Processed')),
    ]
    
    adjustment_number = models.CharField(_('Adjustment Number'), max_length=30, unique=True, editable=False)
    adjustment_type = models.CharField(_('Adjustment Type'), max_length=20, choices=ADJUSTMENT_TYPES)
    status = models.CharField(_('Status'), max_length=20, choices=STATUS_CHOICES, default='draft')
    
    # Information
    title = models.CharField(_('Title'), max_length=200)
    description = models.TextField(_('Description'))
    reason = models.TextField(_('Reason'))
    
    # Warehouse
    warehouse = models.ForeignKey(Warehouse, on_delete=models.CASCADE, related_name='adjustments')
    
    # Financial Impact
    total_value_change = models.DecimalField(_('Total Value Change'), max_digits=15, decimal_places=0, default=0)
    
    # Approval
    requested_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, 
                                    related_name='requested_adjustments')
    approved_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, 
                                   related_name='approved_adjustments')
    approved_at = models.DateTimeField(_('Approved At'), null=True, blank=True)
    rejection_reason = models.TextField(_('Rejection Reason'), null=True, blank=True)
    
    # Processing
    processed_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, 
                                    related_name='processed_adjustments')
    processed_at = models.DateTimeField(_('Processed At'), null=True, blank=True)
    
    # Time Tracking
    created_at = models.DateTimeField(_('Created At'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Updated At'), auto_now=True)
    
    class Meta:
        verbose_name = _('Stock Adjustment')
        verbose_name_plural = _('Stock Adjustments')
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['adjustment_number']),
            models.Index(fields=['warehouse', 'status']),
            models.Index(fields=['adjustment_type']),
        ]
    
    def save(self, *args, **kwargs):
        if not self.adjustment_number:
            self.adjustment_number = f"ADJ-{timezone.now().strftime('%Y%m%d')}-{uuid.uuid4().hex[:8].upper()}"
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.adjustment_number} - {self.title}"

class StockAdjustmentItem(models.Model):
    """
    آیتم‌های تعدیل موجودی
    """
    adjustment = models.ForeignKey(StockAdjustment, on_delete=models.CASCADE, related_name='items')
    inventory = models.ForeignKey(Inventory, on_delete=models.CASCADE)
    
    # System Count
    system_quantity = models.IntegerField(_('System Quantity'))
    
    # Actual Count
    actual_quantity = models.IntegerField(_('Actual Quantity'))
    counted_quantity = models.IntegerField(_('Counted Quantity'))
    
    # Difference
    quantity_difference = models.IntegerField(_('Quantity Difference'))
    
    # Cost
    unit_cost = models.DecimalField(_('Unit Cost'), max_digits=12, decimal_places=0)
    total_value_change = models.DecimalField(_('Total Value Change'), max_digits=15, decimal_places=0)
    
    # Notes
    notes = models.TextField(_('Notes'), null=True, blank=True)
    
    created_at = models.DateTimeField(_('Created At'), auto_now_add=True)
    
    class Meta:
        verbose_name = _('Stock Adjustment Item')
        verbose_name_plural = _('Stock Adjustment Items')
        unique_together = ['adjustment', 'inventory']
    
    def __str__(self):
        return f"{self.adjustment.adjustment_number} - {self.inventory}"
    
    def save(self, *args, **kwargs):
        self.quantity_difference = self.actual_quantity - self.system_quantity
        self.total_value_change = self.quantity_difference * self.unit_cost
        super().save(*args, **kwargs)

class PurchaseOrder(models.Model):
    """
    مدل سفارش خرید - برای ورود کالا به انبار
    """
    STATUS_CHOICES = [
        ('draft', _('Draft')),
        ('sent', _('Sent')),
        ('confirmed', _('Confirmed')),
        ('received_partial', _('Partially Received')),
        ('received', _('Received')),
        ('cancelled', _('Cancelled')),
    ]
    
    order_number = models.CharField(_('Order Number'), max_length=30, unique=True, editable=False)
    supplier = models.CharField(_('Supplier'), max_length=200)
    supplier_email = models.EmailField(_('Supplier Email'), null=True, blank=True)
    supplier_phone = models.CharField(_('Supplier Phone'), max_length=20, null=True, blank=True)
    
    # Warehouse
    receiving_warehouse = models.ForeignKey(Warehouse, on_delete=models.CASCADE, related_name='purchase_orders')
    
    # Status
    status = models.CharField(_('Status'), max_length=20, choices=STATUS_CHOICES, default='draft')
    
    # Financial
    subtotal = models.DecimalField(_('Subtotal'), max_digits=15, decimal_places=0, default=0)
    tax_amount = models.DecimalField(_('Tax Amount'), max_digits=15, decimal_places=0, default=0)
    shipping_cost = models.DecimalField(_('Shipping Cost'), max_digits=15, decimal_places=0, default=0)
    total_amount = models.DecimalField(_('Total Amount'), max_digits=15, decimal_places=0, default=0)
    
    # Dates
    order_date = models.DateTimeField(_('Order Date'), auto_now_add=True)
    expected_date = models.DateField(_('Expected Date'), null=True, blank=True)
    received_date = models.DateField(_('Received Date'), null=True, blank=True)
    
    # Notes
    notes = models.TextField(_('Notes'), null=True, blank=True)
    internal_notes = models.TextField(_('Internal Notes'), null=True, blank=True)
    
    # Created by
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='created_purchase_orders')
    
    created_at = models.DateTimeField(_('Created At'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Updated At'), auto_now=True)
    
    class Meta:
        verbose_name = _('Purchase Order')
        verbose_name_plural = _('Purchase Orders')
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['order_number']),
            models.Index(fields=['supplier']),
            models.Index(fields=['receiving_warehouse']),
            models.Index(fields=['status']),
        ]
    
    def save(self, *args, **kwargs):
        if not self.order_number:
            self.order_number = f"PO-{timezone.now().strftime('%Y%m%d')}-{uuid.uuid4().hex[:8].upper()}"
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.order_number} - {self.supplier}"

class PurchaseOrderItem(models.Model):
    """
    آیتم‌های سفارش خرید
    """
    purchase_order = models.ForeignKey(PurchaseOrder, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    variant = models.ForeignKey(ProductVariant, on_delete=models.CASCADE, null=True, blank=True)
    
    # Order Details
    quantity = models.PositiveIntegerField(_('Quantity'))
    unit_price = models.DecimalField(_('Unit Price'), max_digits=12, decimal_places=0)
    total_price = models.DecimalField(_('Total Price'), max_digits=15, decimal_places=0)
    
    # Receiving
    quantity_received = models.PositiveIntegerField(_('Quantity Received'), default=0)
    quantity_remaining = models.PositiveIntegerField(_('Quantity Remaining'), default=0)
    
    # Product Information (saved for history)
    product_title = models.CharField(_('Product Title'), max_length=200)
    product_sku = models.CharField(_('Product SKU'), max_length=50)
    
    # Additional Information
    notes = models.TextField(_('Notes'), null=True, blank=True)
    
    created_at = models.DateTimeField(_('Created At'), auto_now_add=True)
    
    class Meta:
        verbose_name = _('Purchase Order Item')
        verbose_name_plural = _('Purchase Order Items')
    
    def __str__(self):
        return f"{self.purchase_order.order_number} - {self.product_title}"
    
    def save(self, *args, **kwargs):
        self.total_price = self.quantity * self.unit_price
        self.quantity_remaining = self.quantity - self.quantity_received
        super().save(*args, **kwargs)

# ==============================================================================
# CART MODELS - Enhanced with Session Support
# ==============================================================================

class Cart(models.Model):
    """
    سبد خرید با پشتیبانی از مهمان و کاربران
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='cart', null=True, blank=True)
    session_key = models.CharField(_('Session Key'), max_length=40, null=True, blank=True)
    
    # Cart Information
    coupon = models.ForeignKey('Coupon', on_delete=models.SET_NULL, null=True, blank=True)
    discount_amount = models.DecimalField(_('Discount Amount'), max_digits=12, decimal_places=0, default=0)
    
    # Calculated Fields
    subtotal = models.DecimalField(_('Subtotal'), max_digits=12, decimal_places=0, default=0)
    tax_amount = models.DecimalField(_('Tax Amount'), max_digits=12, decimal_places=0, default=0)
    shipping_cost = models.DecimalField(_('Shipping Cost'), max_digits=12, decimal_places=0, default=0)
    total_amount = models.DecimalField(_('Total Amount'), max_digits=12, decimal_places=0, default=0)
    
    # Status
    is_active = models.BooleanField(_('Active'), default=True)
    is_abandoned = models.BooleanField(_('Abandoned'), default=False)
    
    created_at = models.DateTimeField(_('Created At'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Updated At'), auto_now=True)
    expires_at = models.DateTimeField(_('Expires At'), null=True, blank=True)
    
    class Meta:
        verbose_name = _('Cart')
        verbose_name_plural = _('Carts')
        indexes = [
            models.Index(fields=['user']),
            models.Index(fields=['session_key']),
            models.Index(fields=['is_active']),
        ]
    
    def __str__(self):
        if self.user:
            return f"Cart of {self.user.username}"
        return f"Guest Cart ({self.session_key[:8]}...)"
    
    def recalculate_totals(self):
        """Recalculate cart totals"""
        from utils.utils import calculate_tax_amount
        
        # Calculate subtotal
        self.subtotal = sum(item.get_total_price() for item in self.items.all())
        
        # Calculate tax
        self.tax_amount = calculate_tax_amount(self.subtotal)
        
        # Calculate total
        self.total_amount = self.subtotal + self.tax_amount + self.shipping_cost - self.discount_amount
        
        self.save(update_fields=['subtotal', 'tax_amount', 'total_amount'])
    
    def get_item_count(self):
        """Get total number of items in cart"""
        return sum(item.quantity for item in self.items.all())

class CartItem(models.Model):
    """
    آیتم‌های سبد خرید
    """
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    variant = models.ForeignKey(ProductVariant, on_delete=models.CASCADE, null=True, blank=True)
    quantity = models.PositiveIntegerField(_('Quantity'), default=1, validators=[MinValueValidator(1)])
    unit_price = models.DecimalField(_('Unit Price'), max_digits=12, decimal_places=0)
    total_price = models.DecimalField(_('Total Price'), max_digits=12, decimal_places=0)
    
    created_at = models.DateTimeField(_('Created At'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Updated At'), auto_now=True)
    
    class Meta:
        verbose_name = _('Cart Item')
        verbose_name_plural = _('Cart Items')
        unique_together = ['cart', 'product', 'variant']
        indexes = [
            models.Index(fields=['cart', 'product']),
        ]
    
    def __str__(self):
        variant_info = f" - {self.variant.name}" if self.variant else ""
        return f"{self.product.title}{variant_info} in Cart"
    
    def get_total_price(self):
        """Calculate total price for this item"""
        return self.unit_price * self.quantity
    
    def save(self, *args, **kwargs):
        self.total_price = self.get_total_price()
        super().save(*args, **kwargs)

# ==============================================================================
# ORDER MODELS - Enhanced with Full Order Management and Inventory Integration
# ==============================================================================

class Order(models.Model):
    """
    سفارش با تمام ویژگی‌های مدیریت و یکپارچگی با انبارداری
    """
    STATUS_CHOICES = [
        ('pending', _('Pending Payment')),
        ('paid', _('Paid')),
        ('processing', _('Processing')),
        ('packed', _('Packed')),  # اضافه شده
        ('shipped', _('Shipped')),
        ('delivered', _('Delivered')),
        ('cancelled', _('Cancelled')),
        ('refunded', _('Refunded')),
        ('partially_refunded', _('Partially Refunded')),
        ('failed', _('Failed')),
    ]
    
    PAYMENT_STATUS_CHOICES = [
        ('pending', _('Pending')),
        ('paid', _('Paid')),
        ('failed', _('Failed')),
        ('refunded', _('Refunded')),
        ('partially_refunded', _('Partially Refunded')),
    ]
    
    # Order Information
    order_number = models.CharField(_('Order Number'), max_length=20, unique=True, editable=False)
    customer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='orders')
    seller = models.ForeignKey(SellerProfile, on_delete=models.CASCADE, related_name='orders')
    
    # Status
    status = models.CharField(_('Status'), max_length=20, choices=STATUS_CHOICES, default='pending')
    payment_status = models.CharField(_('Payment Status'), max_length=20, choices=PAYMENT_STATUS_CHOICES, default='pending')
    
    # Warehouse Information - اضافه شده
    warehouse = models.ForeignKey(Warehouse, on_delete=models.SET_NULL, null=True, blank=True, related_name='orders')
    
    # Shipping Information
    shipping_address = models.ForeignKey(Address, on_delete=models.SET_NULL, null=True, related_name='shipping_orders')
    billing_address = models.ForeignKey(Address, on_delete=models.SET_NULL, null=True, related_name='billing_orders')
    shipping_method = models.ForeignKey('ShippingMethod', on_delete=models.SET_NULL, null=True, blank=True)
    
    # Financial Information
    subtotal = models.DecimalField(_('Subtotal'), max_digits=12, decimal_places=0)
    tax_amount = models.DecimalField(_('Tax Amount'), max_digits=12, decimal_places=0, default=0)
    shipping_cost = models.DecimalField(_('Shipping Cost'), max_digits=12, decimal_places=0, default=0)
    discount_amount = models.DecimalField(_('Discount Amount'), max_digits=12, decimal_places=0, default=0)
    total_amount = models.DecimalField(_('Total Amount'), max_digits=12, decimal_places=0)
    
    # Coupons and Promotions
    coupon = models.ForeignKey('Coupon', on_delete=models.SET_NULL, null=True, blank=True)
    
    # Tracking
    tracking_code = models.CharField(_('Tracking Code'), max_length=50, null=True, blank=True)
    
    # Inventory Status - اضافه شده
    inventory_reserved = models.BooleanField(_('Inventory Reserved'), default=False)
    inventory_reserved_at = models.DateTimeField(_('Inventory Reserved At'), null=True, blank=True)
    inventory_fulfilled = models.BooleanField(_('Inventory Fulfilled'), default=False)
    inventory_fulfilled_at = models.DateTimeField(_('Inventory Fulfilled At'), null=True, blank=True)
    
    # Notes
    notes = models.TextField(_('Customer Notes'), null=True, blank=True)
    admin_notes = models.TextField(_('Admin Notes'), null=True, blank=True)
    seller_notes = models.TextField(_('Seller Notes'), null=True, blank=True)
    
    # Time Tracking
    created_at = models.DateTimeField(_('Created At'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Updated At'), auto_now=True)
    paid_at = models.DateTimeField(_('Paid At'), null=True, blank=True)
    processed_at = models.DateTimeField(_('Processed At'), null=True, blank=True)  # اضافه شده
    packed_at = models.DateTimeField(_('Packed At'), null=True, blank=True)  # اضافه شده
    shipped_at = models.DateTimeField(_('Shipped At'), null=True, blank=True)
    delivered_at = models.DateTimeField(_('Delivered At'), null=True, blank=True)
    cancelled_at = models.DateTimeField(_('Cancelled At'), null=True, blank=True)
    
    # Additional Information
    ip_address = models.GenericIPAddressField(_('IP Address'), null=True, blank=True)
    user_agent = models.TextField(_('User Agent'), null=True, blank=True)
    currency = models.CharField(_('Currency'), max_length=3, default='IRR')
    language = models.CharField(_('Language'), max_length=10, default='fa')
    
    class Meta:
        verbose_name = _('Order')
        verbose_name_plural = _('Orders')
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['order_number']),
            models.Index(fields=['customer']),
            models.Index(fields=['seller']),
            models.Index(fields=['status']),
            models.Index(fields=['payment_status']),
            models.Index(fields=['warehouse']),
            models.Index(fields=['inventory_reserved']),
            models.Index(fields=['created_at']),
        ]
    
    def save(self, *args, **kwargs):
        if not self.order_number:
            self.order_number = f"ORD-{timezone.now().strftime('%Y%m%d')}-{uuid.uuid4().hex[:8].upper()}"
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"Order {self.order_number}"
    
    def get_items_count(self):
        """Get total number of items"""
        return sum(item.quantity for item in self.items.all())
    
    def is_paid(self):
        """Check if order is paid"""
        return self.payment_status in ['paid', 'partially_refunded']
    
    def can_be_cancelled(self):
        """Check if order can be cancelled"""
        return self.status in ['pending', 'paid']
    
    def reserve_inventory(self):
        """Reserve inventory for this order"""
        if self.inventory_reserved:
            return False
        
        success = True
        for item in self.items.all():
            # Find inventory in the specified warehouse
            inventory = Inventory.objects.filter(
                product=item.product,
                variant=item.variant,
                warehouse=self.warehouse
            ).first()
            
            if not inventory or not inventory.reserve_quantity(item.quantity):
                success = False
                break
        
        if success:
            self.inventory_reserved = True
            self.inventory_reserved_at = timezone.now()
            self.status = 'processing'
            self.save(update_fields=['inventory_reserved', 'inventory_reserved_at', 'status'])
        else:
            # Rollback reservations
            for item in self.items.all():
                inventory = Inventory.objects.filter(
                    product=item.product,
                    variant=item.variant,
                    warehouse=self.warehouse
                ).first()
                if inventory:
                    inventory.release_reservation(item.quantity)
        
        return success
    
    def fulfill_inventory(self):
        """Fulfill reserved inventory"""
        if not self.inventory_reserved or self.inventory_fulfilled:
            return False
        
        success = True
        for item in self.items.all():
            inventory = Inventory.objects.filter(
                product=item.product,
                variant=item.variant,
                warehouse=self.warehouse
            ).first()
            
            if not inventory or not inventory.deduct_quantity(item.quantity):
                success = False
                break
        
        if success:
            # Create stock movements
            for item in self.items.all():
                inventory = Inventory.objects.filter(
                    product=item.product,
                    variant=item.variant,
                    warehouse=self.warehouse
                ).first()
                
                StockMovement.objects.create(
                    inventory=inventory,
                    movement_type='sale_out',
                    quantity=-item.quantity,
                    quantity_before=inventory.quantity_on_hand + item.quantity,
                    quantity_after=inventory.quantity_on_hand,
                    reference_type='order',
                    reference_id=self.id,
                    reference_number=self.order_number,
                    unit_cost=inventory.unit_cost,
                    total_cost=item.quantity * inventory.unit_cost if inventory.unit_cost else 0,
                    notes=f"Order {self.order_number} fulfillment"
                )
            
            self.inventory_fulfilled = True
            self.inventory_fulfilled_at = timezone.now()
            self.status = 'packed'
            self.save(update_fields=['inventory_fulfilled', 'inventory_fulfilled_at', 'status'])
        
        return success

class OrderItem(models.Model):
    """
    آیتم‌های سفارش با یکپارچگی انبارداری
    """
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True)
    variant = models.ForeignKey(ProductVariant, on_delete=models.SET_NULL, null=True, blank=True)
    
    # Product Information (saved for history)
    product_title = models.CharField(_('Product Title'), max_length=200)
    product_sku = models.CharField(_('Product SKU'), max_length=50, null=True, blank=True)
    product_image = models.ImageField(_('Product Image'), upload_to='order_items/', null=True, blank=True)
    
    # Order Details
    quantity = models.PositiveIntegerField(_('Quantity'))
    unit_price = models.DecimalField(_('Unit Price'), max_digits=12, decimal_places=0)
    total_price = models.DecimalField(_('Total Price'), max_digits=12, decimal_places=0)
    
    # Inventory Information
    quantity_fulfilled = models.PositiveIntegerField(_('Quantity Fulfilled'), default=0)
    quantity_reserved = models.PositiveIntegerField(_('Quantity Reserved'), default=0)
    
    # Status
    status = models.CharField(_('Item Status'), max_length=20, default='processing')
    
    created_at = models.DateTimeField(_('Created At'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Updated At'), auto_now=True)
    
    class Meta:
        verbose_name = _('Order Item')
        verbose_name_plural = _('Order Items')
    
    def __str__(self):
        return f"{self.product_title} in Order {self.order.order_number}"

# ==============================================================================
# PAYMENT MODELS - Enhanced with Multiple Gateways
# ==============================================================================

class Payment(models.Model):
    """
    پرداخت با پشتیبانی از درگاه‌های مختلف
    """
    STATUS_CHOICES = [
        ('pending', _('Pending')),
        ('processing', _('Processing')),
        ('completed', _('Completed')),
        ('failed', _('Failed')),
        ('cancelled', _('Cancelled')),
        ('refunded', _('Refunded')),
        ('partially_refunded', _('Partially Refunded')),
    ]
    
    METHOD_CHOICES = [
        ('credit_card', _('Credit Card')),
        ('debit_card', _('Debit Card')),
        ('bank_transfer', _('Bank Transfer')),
        ('wallet', _('Wallet')),
        ('cash_on_delivery', _('Cash on Delivery')),
        ('zarinpal', _('Zarinpal')),
        ('idpay', _('IDPay')),
        ('paypal', _('PayPal')),
        ('stripe', _('Stripe')),
    ]
    
    # Payment Information
    payment_number = models.CharField(_('Payment Number'), max_length=30, unique=True, editable=False)
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='payments')
    amount = models.DecimalField(_('Amount'), max_digits=12, decimal_places=0)
    method = models.CharField(_('Method'), max_length=20, choices=METHOD_CHOICES)
    status = models.CharField(_('Status'), max_length=20, choices=STATUS_CHOICES, default='pending')
    
    # Gateway Information
    gateway = models.CharField(_('Gateway'), max_length=50, null=True, blank=True)
    transaction_id = models.CharField(_('Transaction ID'), max_length=100, null=True, blank=True)
    reference_id = models.CharField(_('Reference ID'), max_length=100, null=True, blank=True)
    authority = models.CharField(_('Authority'), max_length=100, null=True, blank=True)
    
    # Gateway Response
    gateway_response = models.JSONField(_('Gateway Response'), null=True, blank=True)
    
    # Fee Information
    gateway_fee = models.DecimalField(_('Gateway Fee'), max_digits=10, decimal_places=0, default=0)
    tax_amount = models.DecimalField(_('Tax Amount'), max_digits=10, decimal_places=0, default=0)
    net_amount = models.DecimalField(_('Net Amount'), max_digits=12, decimal_places=0, null=True, blank=True)
    
    # Refund Information
    refund_amount = models.DecimalField(_('Refund Amount'), max_digits=12, decimal_places=0, default=0)
    refund_reason = models.TextField(_('Refund Reason'), null=True, blank=True)
    
    # Time Tracking
    created_at = models.DateTimeField(_('Created At'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Updated At'), auto_now=True)
    paid_at = models.DateTimeField(_('Paid At'), null=True, blank=True)
    expired_at = models.DateTimeField(_('Expired At'), null=True, blank=True)
    
    # Additional Information
    ip_address = models.GenericIPAddressField(_('IP Address'), null=True, blank=True)
    user_agent = models.TextField(_('User Agent'), null=True, blank=True)
    
    class Meta:
        verbose_name = _('Payment')
        verbose_name_plural = _('Payments')
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['payment_number']),
            models.Index(fields=['order']),
            models.Index(fields=['status']),
            models.Index(fields=['method']),
            models.Index(fields=['transaction_id']),
        ]
    
    def save(self, *args, **kwargs):
        if not self.payment_number:
            self.payment_number = f"PAY-{timezone.now().strftime('%Y%m%d')}-{uuid.uuid4().hex[:8].upper()}"
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"Payment {self.payment_number} for Order {self.order.order_number}"

class Refund(models.Model):
    """
    مدل بازگشت وجه
    """
    STATUS_CHOICES = [
        ('requested', _('Requested')),
        ('processing', _('Processing')),
        ('approved', _('Approved')),
        ('rejected', _('Rejected')),
        ('completed', _('Completed')),
    ]
    
    payment = models.ForeignKey(Payment, on_delete=models.CASCADE, related_name='refunds')
    refund_number = models.CharField(_('Refund Number'), max_length=30, unique=True, editable=False)
    amount = models.DecimalField(_('Amount'), max_digits=12, decimal_places=0)
    reason = models.TextField(_('Reason'))
    status = models.CharField(_('Status'), max_length=20, choices=STATUS_CHOICES, default='requested')
    
    # Processing Information
    processed_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='processed_refunds')
    refund_reference = models.CharField(_('Refund Reference'), max_length=100, null=True, blank=True)
    gateway_response = models.JSONField(_('Gateway Response'), null=True, blank=True)
    
    # Notes
    admin_notes = models.TextField(_('Admin Notes'), null=True, blank=True)
    customer_notes = models.TextField(_('Customer Notes'), null=True, blank=True)
    
    # Time Tracking
    created_at = models.DateTimeField(_('Created At'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Updated At'), auto_now=True)
    processed_at = models.DateTimeField(_('Processed At'), null=True, blank=True)
    
    class Meta:
        verbose_name = _('Refund')
        verbose_name_plural = _('Refunds')
        ordering = ['-created_at']
    
    def save(self, *args, **kwargs):
        if not self.refund_number:
            self.refund_number = f"REF-{timezone.now().strftime('%Y%m%d')}-{uuid.uuid4().hex[:8].upper()}"
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"Refund {self.refund_number} for Payment {self.payment.payment_number}"

# ==============================================================================
# SHIPPING MODELS - Enhanced with Full Tracking
# ==============================================================================

class ShippingMethod(models.Model):
    """
    روش‌های ارسال
    """
    name = models.CharField(_('Name'), max_length=100)
    description = models.TextField(_('Description'), blank=True)
    code = models.CharField(_('Code'), max_length=50, unique=True)
    
    # Pricing
    base_cost = models.DecimalField(_('Base Cost'), max_digits=10, decimal_places=0, default=0)
    cost_per_kg = models.DecimalField(_('Cost per KG'), max_digits=8, decimal_places=0, default=0)
    free_shipping_threshold = models.DecimalField(_('Free Shipping Threshold'), max_digits=12, decimal_places=0, null=True, blank=True)
    
    # Delivery
    estimated_days = models.PositiveIntegerField(_('Estimated Days'), default=0)
    max_weight = models.DecimalField(_('Max Weight'), max_digits=8, decimal_places=2, null=True, blank=True)
    max_dimensions = models.JSONField(_('Max Dimensions'), default=dict, blank=True)
    
    # Coverage
    coverage_areas = models.JSONField(_('Coverage Areas'), default=list, blank=True)
    excluded_areas = models.JSONField(_('Excluded Areas'), default=list, blank=True)
    
    # Status
    is_active = models.BooleanField(_('Active'), default=True)
    is_default = models.BooleanField(_('Default'), default=False)
    sort_order = models.PositiveIntegerField(_('Sort Order'), default=0)
    
    created_at = models.DateTimeField(_('Created At'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Updated At'), auto_now=True)
    
    class Meta:
        verbose_name = _('Shipping Method')
        verbose_name_plural = _('Shipping Methods')
        ordering = ['sort_order', 'name']
    
    def __str__(self):
        return self.name

class Shipment(models.Model):
    """
    مدل ارسال کالا
    """
    STATUS_CHOICES = [
        ('pending', _('Pending')),
        ('picked_up', _('Picked Up')),
        ('in_transit', _('In Transit')),
        ('out_for_delivery', _('Out for Delivery')),
        ('delivered', _('Delivered')),
        ('failed', _('Failed')),
        ('returned', _('Returned')),
        ('lost', _('Lost')),
    ]
    
    order = models.OneToOneField(Order, on_delete=models.CASCADE, related_name='shipment')
    tracking_number = models.CharField(_('Tracking Number'), max_length=100, null=True, blank=True)
    tracking_url = models.URLField(_('Tracking URL'), null=True, blank=True)
    
    # Shipping Information
    shipping_method = models.ForeignKey(ShippingMethod, on_delete=models.SET_NULL, null=True)
    carrier_name = models.CharField(_('Carrier Name'), max_length=100, null=True, blank=True)
    carrier_phone = models.CharField(_('Carrier Phone'), max_length=20, null=True, blank=True)
    
    # Status
    status = models.CharField(_('Status'), max_length=20, choices=STATUS_CHOICES, default='pending')
    
    # Time Tracking
    estimated_delivery = models.DateTimeField(_('Estimated Delivery'), null=True, blank=True)
    actual_delivery = models.DateTimeField(_('Actual Delivery'), null=True, blank=True)
    shipped_at = models.DateTimeField(_('Shipped At'), null=True, blank=True)
    delivered_at = models.DateTimeField(_('Delivered At'), null=True, blank=True)
    
    # Delivery Address
    delivery_address = models.TextField(_('Delivery Address'), null=True, blank=True)
    delivery_instructions = models.TextField(_('Delivery Instructions'), null=True, blank=True)
    
    # Notes
    notes = models.TextField(_('Notes'), null=True, blank=True)
    internal_notes = models.TextField(_('Internal Notes'), null=True, blank=True)
    
    # Cost
    shipping_cost = models.DecimalField(_('Shipping Cost'), max_digits=10, decimal_places=0, default=0)
    insurance_cost = models.DecimalField(_('Insurance Cost'), max_digits=10, decimal_places=0, default=0)
    
    created_at = models.DateTimeField(_('Created At'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Updated At'), auto_now=True)
    
    class Meta:
        verbose_name = _('Shipment')
        verbose_name_plural = _('Shipments')
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Shipment for Order {self.order.order_number}"

class TrackingEvent(models.Model):
    """
    رویدادهای پیگیری ارسال
    """
    shipment = models.ForeignKey(Shipment, on_delete=models.CASCADE, related_name='tracking_events')
    status = models.CharField(_('Status'), max_length=50)
    location = models.CharField(_('Location'), max_length=200, null=True, blank=True)
    description = models.TextField(_('Description'))
    
    # Timestamp
    timestamp = models.DateTimeField(_('Timestamp'))
    
    # Additional Information
    event_code = models.CharField(_('Event Code'), max_length=50, null=True, blank=True)
    city = models.CharField(_('City'), max_length=100, null=True, blank=True)
    province = models.CharField(_('Province'), max_length=100, null=True, blank=True)
    country = models.CharField(_('Country'), max_length=100, null=True, blank=True)
    
    created_at = models.DateTimeField(_('Created At'), auto_now_add=True)
    
    class Meta:
        verbose_name = _('Tracking Event')
        verbose_name_plural = _('Tracking Events')
        ordering = ['-timestamp']
    
    def __str__(self):
        return f"{self.shipment.tracking_number} - {self.status}"

# ==============================================================================
# WISHLIST MODELS
# ==============================================================================

class Wishlist(models.Model):
    """
    علاقه‌مندی‌ها
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='wishlist')
    name = models.CharField(_('Wishlist Name'), max_length=100, default='My Wishlist')
    description = models.TextField(_('Description'), blank=True)
    is_public = models.BooleanField(_('Public'), default=False)
    share_token = models.UUIDField(_('Share Token'), default=uuid.uuid4, editable=False, unique=True)
    
    created_at = models.DateTimeField(_('Created At'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Updated At'), auto_now=True)
    
    class Meta:
        verbose_name = _('Wishlist')
        verbose_name_plural = _('Wishlists')
    
    def __str__(self):
        return f"{self.name} - {self.user.username}"

class WishlistItem(models.Model):
    """
    آیتم‌های علاقه‌مندی‌ها
    """
    wishlist = models.ForeignKey(Wishlist, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    variant = models.ForeignKey(ProductVariant, on_delete=models.CASCADE, null=True, blank=True)
    notes = models.TextField(_('Notes'), blank=True)
    priority = models.PositiveIntegerField(_('Priority'), default=1)  # 1=High, 2=Medium, 3=Low
    
    added_at = models.DateTimeField(_('Added At'), auto_now_add=True)
    
    class Meta:
        verbose_name = _('Wishlist Item')
        verbose_name_plural = _('Wishlist Items')
        unique_together = ['wishlist', 'product', 'variant']
        ordering = ['priority', '-added_at']
    
    def __str__(self):
        variant_info = f" - {self.variant.name}" if self.variant else ""
        return f"{self.product.title}{variant_info} in {self.wishlist.name}"

# ==============================================================================
# COUPON MODELS - Enhanced with Advanced Features
# ==============================================================================

class Coupon(models.Model):
    """
    کدهای تخفیف پیشرفته
    """
    DISCOUNT_TYPES = [
        ('percentage', _('Percentage')),
        ('fixed', _('Fixed Amount')),
        ('buy_x_get_y', _('Buy X Get Y')),
        ('free_shipping', _('Free Shipping')),
    ]
    
    OCCASION_CHOICES = [
        ('none', _('None')),
        ('new_year', _('New Year')),
        ('norooz', _('Norooz')),
        ('yalda', _('Yalda')),
        ('eid_fitr', _('Eid Fitr')),
        ('eid_qorban', _('Eid Qorban')),
        ('valentine', _('Valentine')),
        ('mother_day', _('Mother Day')),
        ('father_day', _('Father Day')),
        ('teacher_day', _('Teacher Day')),
        ('student_day', _('Student Day')),
        ('ramadan', _('Ramadan')),
        ('muharram', _('Muharram')),
        ('safar', _('Safar')),
        ('custom', _('Custom')),
    ]
    
    # Basic Information
    code = models.CharField(_('Coupon Code'), max_length=20, unique=True)
    name = models.CharField(_('Coupon Name'), max_length=100)
    description = models.TextField(_('Description'), blank=True)
    
    # Discount Configuration
    discount_type = models.CharField(_('Discount Type'), max_length=20, choices=DISCOUNT_TYPES)
    discount_value = models.DecimalField(_('Discount Value'), max_digits=10, decimal_places=2)
    
    # Buy X Get Y Configuration
    buy_quantity = models.PositiveIntegerField(_('Buy Quantity'), null=True, blank=True)
    get_quantity = models.PositiveIntegerField(_('Get Quantity'), null=True, blank=True)
    get_discount_type = models.CharField(_('Get Discount Type'), max_length=20, choices=DISCOUNT_TYPES, null=True, blank=True)
    get_discount_value = models.DecimalField(_('Get Discount Value'), max_digits=10, decimal_places=2, null=True, blank=True)
    
    # Restrictions
    minimum_amount = models.DecimalField(_('Minimum Amount'), max_digits=12, decimal_places=0, default=0)
    maximum_discount = models.DecimalField(_('Maximum Discount'), max_digits=10, decimal_places=0, null=True, blank=True)
    
    # Usage Limits
    usage_limit = models.PositiveIntegerField(_('Usage Limit'), null=True, blank=True)
    usage_limit_per_user = models.PositiveIntegerField(_('Usage Limit Per User'), null=True, blank=True)
    usage_count = models.PositiveIntegerField(_('Used Count'), default=0)
    
    # Product/Category Restrictions
    products = models.ManyToManyField(Product, blank=True, related_name='coupons')
    categories = models.ManyToManyField(Category, blank=True, related_name='coupons')
    brands = models.ManyToManyField(Brand, blank=True, related_name='coupons')
    sellers = models.ManyToManyField(SellerProfile, blank=True, related_name='coupons')
    exclude_products = models.ManyToManyField(Product, blank=True, related_name='excluded_coupons')
    exclude_categories = models.ManyToManyField(Category, blank=True, related_name='excluded_coupons')
    
    # User Restrictions
    users = models.ManyToManyField(User, blank=True, related_name='coupons')
    user_groups = models.ManyToManyField('auth.Group', blank=True, related_name='coupons')
    first_time_customers_only = models.BooleanField(_('First Time Customers Only'), default=False)
    
    # Time Restrictions
    start_date = models.DateTimeField(_('Start Date'))
    end_date = models.DateTimeField(_('End Date'))
    
    # Occasion
    occasion = models.CharField(_('Occasion'), max_length=20, choices=OCCASION_CHOICES, default='none')
    custom_occasion_name = models.CharField(_('Custom Occasion Name'), max_length=100, null=True, blank=True)
    
    # Status
    is_active = models.BooleanField(_('Active'), default=True)
    is_public = models.BooleanField(_('Public'), default=True)
    
    # Additional Settings
    free_shipping = models.BooleanField(_('Free Shipping'), default=False)
    stackable = models.BooleanField(_('Stackable'), default=False)  # Can be combined with other coupons
    
    created_at = models.DateTimeField(_('Created At'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Updated At'), auto_now=True)
    
    class Meta:
        verbose_name = _('Coupon')
        verbose_name_plural = _('Coupons')
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['code']),
            models.Index(fields=['is_active']),
            models.Index(fields=['start_date', 'end_date']),
        ]
    
    def __str__(self):
        return f"{self.code} - {self.name}"
    
    def is_valid(self, user=None, cart_total=0):
        """Check if coupon is valid"""
        now = timezone.now()
        
        # Check time validity
        if not (self.start_date <= now <= self.end_date):
            return False, "Coupon is expired or not yet active"
        
        # Check usage limits
        if self.usage_limit and self.usage_count >= self.usage_limit:
            return False, "Coupon usage limit reached"
        
        # Check minimum amount
        if cart_total < self.minimum_amount:
            return False, f"Minimum purchase amount is {self.minimum_amount}"
        
        # Check user restrictions
        if user:
            # First time customers only
            if self.first_time_customers_only and user.orders.exists():
                return False, "Coupon is for first time customers only"
            
            # Usage limit per user
            if self.usage_limit_per_user:
                user_usage = CouponUsage.objects.filter(coupon=self, user=user).count()
                if user_usage >= self.usage_limit_per_user:
                    return False, "You have reached the usage limit for this coupon"
            
            # Specific users
            if self.users.exists() and user not in self.users.all():
                return False, "Coupon is not valid for your account"
        
        return True, "Valid"
    
    def calculate_discount(self, cart_total, cart_items=None):
        """Calculate discount amount"""
        if self.discount_type == 'percentage':
            discount = (cart_total * self.discount_value) / 100
            if self.maximum_discount:
                discount = min(discount, self.maximum_discount)
        elif self.discount_type == 'fixed':
            discount = self.discount_value
        elif self.discount_type == 'free_shipping':
            return 0  # Free shipping is handled separately
        elif self.discount_type == 'buy_x_get_y' and cart_items:
            # Calculate Buy X Get Y discount
            discount = 0
            # This would need complex logic based on cart items
            # For now, return the discount value
            discount = self.get_discount_value or self.discount_value
        else:
            discount = self.discount_value
        
        return min(discount, cart_total)

class CouponUsage(models.Model):
    """
    استفاده از کدهای تخفیف
    """
    coupon = models.ForeignKey(Coupon, on_delete=models.CASCADE, related_name='usages')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='coupon_usages')
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='coupon_usages')
    discount_amount = models.DecimalField(_('Discount Amount'), max_digits=10, decimal_places=0)
    
    used_at = models.DateTimeField(_('Used At'), auto_now_add=True)
    
    class Meta:
        verbose_name = _('Coupon Usage')
        verbose_name_plural = _('Coupon Usages')
        unique_together = ['coupon', 'user', 'order']
        ordering = ['-used_at']
    
    def __str__(self):
        return f"{self.user.username} used {self.coupon.code} - {self.discount_amount}"

# ==============================================================================
# REVIEW MODELS - Enhanced with Media Support
# ==============================================================================

class Review(models.Model):
    """
    نظرات و امتیازدهی
    """
    RATING_CHOICES = [
        (1, _('1 Star')),
        (2, _('2 Stars')),
        (3, _('3 Stars')),
        (4, _('4 Stars')),
        (5, _('5 Stars')),
    ]
    
    STATUS_CHOICES = [
        ('pending', _('Pending')),
        ('approved', _('Approved')),
        ('rejected', _('Rejected')),
        ('hidden', _('Hidden')),
    ]
    
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='reviews')
    customer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reviews')
    seller = models.ForeignKey(SellerProfile, on_delete=models.CASCADE, related_name='reviews')
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    
    # Review Content
    rating = models.IntegerField(_('Rating'), choices=RATING_CHOICES)
    title = models.CharField(_('Title'), max_length=200)
    content = models.TextField(_('Content'))
    
    # Media Attachments
    images = models.JSONField(_('Images'), default=list, blank=True)  # Store image paths
    videos = models.JSONField(_('Videos'), default=list, blank=True)  # Store video paths
    
    # Status
    status = models.CharField(_('Status'), max_length=20, choices=STATUS_CHOICES, default='pending')
    is_verified_purchase = models.BooleanField(_('Verified Purchase'), default=True)
    is_featured = models.BooleanField(_('Featured'), default=False)
    
    # Seller Response
    seller_response = models.TextField(_('Seller Response'), null=True, blank=True)
    seller_response_date = models.DateTimeField(_('Seller Response Date'), null=True, blank=True)
    
    # Community Interaction
    helpful_count = models.PositiveIntegerField(_('Helpful Count'), default=0)
    not_helpful_count = models.PositiveIntegerField(_('Not Helpful Count'), default=0)
    
    # Moderation
    reported_count = models.PositiveIntegerField(_('Reported Count'), default=0)
    moderation_notes = models.TextField(_('Moderation Notes'), null=True, blank=True)
    
    created_at = models.DateTimeField(_('Created At'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Updated At'), auto_now=True)
    
    class Meta:
        verbose_name = _('Review')
        verbose_name_plural = _('Reviews')
        unique_together = ['product', 'customer', 'order']
        indexes = [
            models.Index(fields=['product', 'status']),
            models.Index(fields=['customer']),
            models.Index(fields=['seller']),
            models.Index(fields=['rating']),
            models.Index(fields=['created_at']),
        ]
    
    def __str__(self):
        return f"Review of {self.product.title} by {self.customer.username}"
    
    def get_helpful_percentage(self):
        """Get helpful percentage"""
        total = self.helpful_count + self.not_helpful_count
        if total == 0:
            return 0
        return int((self.helpful_count / total) * 100)

class ReviewMedia(models.Model):
    """
    رسانه‌های نظرات (تصاویر و ویدیوها)
    """
    MEDIA_TYPES = [
        ('image', _('Image')),
        ('video', _('Video')),
    ]
    
    review = models.ForeignKey(Review, on_delete=models.CASCADE, related_name='media_files')
    media_type = models.CharField(_('Media Type'), max_length=20, choices=MEDIA_TYPES)
    file = models.FileField(_('File'), upload_to='reviews/')
    thumbnail = models.ImageField(_('Thumbnail'), upload_to='reviews/thumbnails/', null=True, blank=True)
    alt_text = models.CharField(_('Alt Text'), max_length=200, null=True, blank=True)
    
    created_at = models.DateTimeField(_('Created At'), auto_now_add=True)
    
    class Meta:
        verbose_name = _('Review Media')
        verbose_name_plural = _('Review Media')
        ordering = ['created_at']
    
    def __str__(self):
        return f"{self.media_type} for review {self.review.id}"

class ReviewHelpful(models.Model):
    """
    رای‌های مفید بودن نظرات
    """
    review = models.ForeignKey(Review, on_delete=models.CASCADE, related_name='helpful_votes')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    is_helpful = models.BooleanField(_('Is Helpful'))  # True for helpful, False for not helpful
    
    created_at = models.DateTimeField(_('Created At'), auto_now_add=True)
    
    class Meta:
        verbose_name = _('Review Helpful Vote')
        verbose_name_plural = _('Review Helpful Votes')
        unique_together = ['review', 'user']
    
    def __str__(self):
        vote_type = "helpful" if self.is_helpful else "not helpful"
        return f"{self.user.username} found review {self.review.id} {vote_type}"

# ==============================================================================
# NOTIFICATION MODELS - Enhanced with Multiple Channels
# ==============================================================================

class Notification(models.Model):
    """
    اطلاع‌رسانی‌های پیشرفته
    """
    TYPES = [
        ('order', _('Order')),
        ('payment', _('Payment')),
        ('shipping', _('Shipping')),
        ('product', _('Product')),
        ('review', _('Review')),
        ('discount', _('Discount')),
        ('system', _('System')),
        ('promotion', _('Promotion')),
        ('security', _('Security')),
        ('marketing', _('Marketing')),
        ('inventory', _('Inventory')),  # اضافه شده
    ]
    
    CHANNELS = [
        ('in_app', _('In App')),
        ('email', _('Email')),
        ('sms', _('SMS')),
        ('push', _('Push')),
        ('whatsapp', _('WhatsApp')),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notifications')
    type = models.CharField(_('Type'), max_length=20, choices=TYPES)
    title = models.CharField(_('Title'), max_length=200)
    message = models.TextField(_('Message'))
    
    # Channels
    channels = models.JSONField(_('Channels'), default=list)
    
    # Status
    is_read = models.BooleanField(_('Read'), default=False)
    is_archived = models.BooleanField(_('Archived'), default=False)
    is_important = models.BooleanField(_('Important'), default=False)
    
    # Delivery Tracking
    email_sent = models.BooleanField(_('Email Sent'), default=False)
    sms_sent = models.BooleanField(_('SMS Sent'), default=False)
    push_sent = models.BooleanField(_('Push Sent'), default=False)
    email_sent_at = models.DateTimeField(_('Email Sent At'), null=True, blank=True)
    sms_sent_at = models.DateTimeField(_('SMS Sent At'), null=True, blank=True)
    push_sent_at = models.DateTimeField(_('Push Sent At'), null=True, blank=True)
    
    # Content
    action_url = models.URLField(_('Action URL'), null=True, blank=True)
    action_text = models.CharField(_('Action Text'), max_length=50, null=True, blank=True)
    icon = models.CharField(_('Icon'), max_length=50, null=True, blank=True)
    color = models.CharField(_('Color'), max_length=7, default='#007bff')  # hex color
    
    # Additional Data
    data = models.JSONField(_('Additional Data'), null=True, blank=True)
    
    # Scheduling
    send_at = models.DateTimeField(_('Send At'), null=True, blank=True)
    
    created_at = models.DateTimeField(_('Created At'), auto_now_add=True)
    read_at = models.DateTimeField(_('Read At'), null=True, blank=True)
    
    class Meta:
        verbose_name = _('Notification')
        verbose_name_plural = _('Notifications')
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['user', 'is_read']),
            models.Index(fields=['type']),
            models.Index(fields=['is_important']),
            models.Index(fields=['created_at']),
        ]
    
    def __str__(self):
        return f"{self.title} for {self.user.username}"

class NotificationTemplate(models.Model):
    """
    قالب‌های اطلاع‌رسانی
    """
    name = models.CharField(_('Template Name'), max_length=100, unique=True)
    type = models.CharField(_('Notification Type'), max_length=20, choices=Notification.TYPES)
    channel = models.CharField(_('Channel'), max_length=20, choices=Notification.CHANNELS)
    
    # Template Content
    subject_template = models.CharField(_('Subject Template'), max_length=200, null=True, blank=True)
    title_template = models.CharField(_('Title Template'), max_length=200)
    message_template = models.TextField(_('Message Template'))
    
    # Additional Fields
    action_url_template = models.URLField(_('Action URL Template'), null=True, blank=True)
    action_text_template = models.CharField(_('Action Text Template'), max_length=50, null=True, blank=True)
    icon_template = models.CharField(_('Icon Template'), max_length=50, null=True, blank=True)
    
    # Settings
    is_active = models.BooleanField(_('Active'), default=True)
    is_default = models.BooleanField(_('Default'), default=False)
    
    created_at = models.DateTimeField(_('Created At'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Updated At'), auto_now=True)
    
    class Meta:
        verbose_name = _('Notification Template')
        verbose_name_plural = _('Notification Templates')
        unique_together = ['type', 'channel']
    
    def __str__(self):
        return f"{self.name} ({self.type} - {self.channel})"

# ==============================================================================
# ENHANCED INVENTORY MODELS - COMPLETING THE INVENTORY SYSTEM
# ==============================================================================

class StockReorder(models.Model):
    """
    مدل سفارش مجدد موجودی
    """
    STATUS_CHOICES = [
        ('draft', _('Draft')),
        ('sent', _('Sent')),
        ('confirmed', _('Confirmed')),
        ('received_partial', _('Partially Received')),
        ('received', _('Received')),
        ('cancelled', _('Cancelled')),
    ]
    
    reorder_number = models.CharField(_('Reorder Number'), max_length=30, unique=True, editable=False)
    warehouse = models.ForeignKey(Warehouse, on_delete=models.CASCADE, related_name='stock_reorders')
    supplier = models.CharField(_('Supplier'), max_length=200)
    
    # Status
    status = models.CharField(_('Status'), max_length=20, choices=STATUS_CHOICES, default='draft')
    
    # Financial
    total_amount = models.DecimalField(_('Total Amount'), max_digits=15, decimal_places=0, default=0)
    
    # Dates
    order_date = models.DateTimeField(_('Order Date'), auto_now_add=True)
    expected_date = models.DateField(_('Expected Date'), null=True, blank=True)
    received_date = models.DateField(_('Received Date'), null=True, blank=True)
    
    # Notes
    notes = models.TextField(_('Notes'), null=True, blank=True)
    
    # Created by
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='created_reorders')
    
    created_at = models.DateTimeField(_('Created At'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Updated At'), auto_now=True)
    
    class Meta:
        verbose_name = _('Stock Reorder')
        verbose_name_plural = _('Stock Reorders')
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['reorder_number']),
            models.Index(fields=['warehouse']),
            models.Index(fields=['status']),
        ]
    
    def save(self, *args, **kwargs):
        if not self.reorder_number:
            self.reorder_number = f"RO-{timezone.now().strftime('%Y%m%d')}-{uuid.uuid4().hex[:8].upper()}"
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.reorder_number} - {self.supplier}"

class StockReorderItem(models.Model):
    """
    آیتم‌های سفارش مجدد موجودی
    """
    reorder = models.ForeignKey(StockReorder, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    variant = models.ForeignKey(ProductVariant, on_delete=models.CASCADE, null=True, blank=True)
    
    # Order Details
    quantity_ordered = models.PositiveIntegerField(_('Quantity Ordered'))
    quantity_received = models.PositiveIntegerField(_('Quantity Received'), default=0)
    unit_price = models.DecimalField(_('Unit Price'), max_digits=12, decimal_places=0)
    total_price = models.DecimalField(_('Total Price'), max_digits=15, decimal_places=0)
    
    # Product Information (saved for history)
    product_title = models.CharField(_('Product Title'), max_length=200)
    product_sku = models.CharField(_('Product SKU'), max_length=50)
    
    created_at = models.DateTimeField(_('Created At'), auto_now_add=True)
    
    class Meta:
        verbose_name = _('Stock Reorder Item')
        verbose_name_plural = _('Stock Reorder Items')
    
    def __str__(self):
        return f"{self.reorder.reorder_number} - {self.product_title}"
    
    def save(self, *args, **kwargs):
        self.total_price = self.quantity_ordered * self.unit_price
        super().save(*args, **kwargs)

class InventoryReport(models.Model):
    """
    گزارش‌های موجودی
    """
    REPORT_TYPES = [
        ('daily', _('Daily Report')),
        ('weekly', _('Weekly Report')),
        ('monthly', _('Monthly Report')),
        ('annual', _('Annual Report')),
        ('custom', _('Custom Report')),
    ]
    
    report_number = models.CharField(_('Report Number'), max_length=30, unique=True, editable=False)
    report_type = models.CharField(_('Report Type'), max_length=20, choices=REPORT_TYPES)
    title = models.CharField(_('Title'), max_length=200)
    description = models.TextField(_('Description'), null=True, blank=True)
    
    # Date Range
    start_date = models.DateField(_('Start Date'))
    end_date = models.DateField(_('End Date'))
    
    # Warehouse
    warehouse = models.ForeignKey(Warehouse, on_delete=models.CASCADE, related_name='inventory_reports')
    
    # Report Data
    total_products = models.PositiveIntegerField(_('Total Products'), default=0)
    total_value = models.DecimalField(_('Total Value'), max_digits=15, decimal_places=0, default=0)
    low_stock_items = models.PositiveIntegerField(_('Low Stock Items'), default=0)
    out_of_stock_items = models.PositiveIntegerField(_('Out of Stock Items'), default=0)
    movements_count = models.PositiveIntegerField(_('Movements Count'), default=0)
    
    # Report File
    report_file = models.FileField(_('Report File'), upload_to='inventory_reports/', null=True, blank=True)
    
    # Status
    is_completed = models.BooleanField(_('Completed'), default=False)
    generated_at = models.DateTimeField(_('Generated At'), null=True, blank=True)
    
    # Created by
    generated_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='generated_reports')
    
    created_at = models.DateTimeField(_('Created At'), auto_now_add=True)
    
    class Meta:
        verbose_name = _('Inventory Report')
        verbose_name_plural = _('Inventory Reports')
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['report_number']),
            models.Index(fields=['warehouse', 'report_type']),
            models.Index(fields=['start_date', 'end_date']),
        ]
    
    def save(self, *args, **kwargs):
        if not self.report_number:
            self.report_number = f"RPT-{timezone.now().strftime('%Y%m%d')}-{uuid.uuid4().hex[:8].upper()}"
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.report_number} - {self.title}"

class InventoryAlert(models.Model):
    """
    هشدارهای انبارداری
    """
    ALERT_TYPES = [
        ('low_stock', _('Low Stock')),
        ('out_of_stock', _('Out of Stock')),
        ('overstock', _('Overstock')),
        ('expiry_warning', _('Expiry Warning')),
        ('expired', _('Expired')),
        ('quality_issue', _('Quality Issue')),
        ('discrepancy', _('Discrepancy')),
        ('theft_alert', _('Theft Alert')),
        ('damage_alert', _('Damage Alert')),
    ]
    
    PRIORITY_CHOICES = [
        ('low', _('Low')),
        ('medium', _('Medium')),
        ('high', _('High')),
        ('critical', _('Critical')),
    ]
    
    STATUS_CHOICES = [
        ('active', _('Active')),
        ('acknowledged', _('Acknowledged')),
        ('resolved', _('Resolved')),
        ('dismissed', _('Dismissed')),
    ]
    
    alert_type = models.CharField(_('Alert Type'), max_length=20, choices=ALERT_TYPES)
    priority = models.CharField(_('Priority'), max_length=20, choices=PRIORITY_CHOICES, default='medium')
    status = models.CharField(_('Status'), max_length=20, choices=STATUS_CHOICES, default='active')
    
    # Reference Information
    inventory = models.ForeignKey(Inventory, on_delete=models.CASCADE, related_name='alerts')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    variant = models.ForeignKey(ProductVariant, on_delete=models.CASCADE, null=True, blank=True)
    warehouse = models.ForeignKey(Warehouse, on_delete=models.CASCADE)
    
    # Alert Details
    title = models.CharField(_('Title'), max_length=200)
    message = models.TextField(_('Message'))
    
    # Threshold Values
    current_quantity = models.PositiveIntegerField(_('Current Quantity'), default=0)
    threshold_value = models.PositiveIntegerField(_('Threshold Value'), null=True, blank=True)
    
    # Dates
    triggered_at = models.DateTimeField(_('Triggered At'), auto_now_add=True)
    acknowledged_at = models.DateTimeField(_('Acknowledged At'), null=True, blank=True)
    resolved_at = models.DateTimeField(_('Resolved At'), null=True, blank=True)
    
    # Assigned To
    assigned_to = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='assigned_alerts')
    acknowledged_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='acknowledged_alerts')
    resolved_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='resolved_alerts')
    
    # Notes
    notes = models.TextField(_('Notes'), null=True, blank=True)
    resolution_notes = models.TextField(_('Resolution Notes'), null=True, blank=True)
    
    # Notification Sent
    notification_sent = models.BooleanField(_('Notification Sent'), default=False)
    notification_sent_at = models.DateTimeField(_('Notification Sent At'), null=True, blank=True)
    
    class Meta:
        verbose_name = _('Inventory Alert')
        verbose_name_plural = _('Inventory Alerts')
        ordering = ['-triggered_at']
        indexes = [
            models.Index(fields=['alert_type', 'status']),
            models.Index(fields=['priority', 'status']),
            models.Index(fields=['warehouse']),
            models.Index(fields=['product']),
            models.Index(fields=['triggered_at']),
        ]
    
    def __str__(self):
        return f"{self.alert_type}: {self.product.title} @ {self.warehouse.code}"

# ==============================================================================
# SETTINGS MODELS
# ==============================================================================

class SiteSettings(models.Model):
    """
    تنظیمات سایت
    """
    # Basic Information
    site_name = models.CharField(_('Site Name'), max_length=100)
    site_url = models.URLField(_('Site URL'))
    site_description = models.TextField(_('Site Description'), blank=True)
    site_keywords = models.CharField(_('Site Keywords'), max_length=200, blank=True)
    
    # Visual Assets
    logo = models.ImageField(_('Logo'), upload_to='settings/', null=True, blank=True)
    favicon = models.ImageField(_('Favicon'), upload_to='settings/', null=True, blank=True)
    banner = models.ImageField(_('Banner'), upload_to='settings/', null=True, blank=True)
    
    # Contact Information
    contact_email = models.EmailField(_('Contact Email'))
    support_email = models.EmailField(_('Support Email'), null=True, blank=True)
    phone = models.CharField(_('Phone'), max_length=20, blank=True)
    mobile = models.CharField(_('Mobile'), max_length=20, blank=True)
    fax = models.CharField(_('Fax'), max_length=20, blank=True)
    address = models.TextField(_('Address'), blank=True)
    
    # Social Media
    social_facebook = models.URLField(_('Facebook'), blank=True)
    social_twitter = models.URLField(_('Twitter'), blank=True)
    social_instagram = models.URLField(_('Instagram'), blank=True)
    social_linkedin = models.URLField(_('LinkedIn'), blank=True)
    social_telegram = models.URLField(_('Telegram'), blank=True)
    social_whatsapp = models.URLField(_('WhatsApp'), blank=True)
    social_youtube = models.URLField(_('YouTube'), blank=True)
    
    # Business Information
    company_name = models.CharField(_('Company Name'), max_length=200, blank=True)
    company_registration = models.CharField(_('Company Registration'), max_length=50, blank=True)
    economic_code = models.CharField(_('Economic Code'), max_length=20, blank=True)
    national_id = models.CharField(_('National ID'), max_length=20, blank=True)
    
    # Store Settings
    currency = models.CharField(_('Currency'), max_length=3, default='IRR')
    currency_symbol = models.CharField(_('Currency Symbol'), max_length=5, default='تومان')
    tax_rate = models.DecimalField(_('Tax Rate'), max_digits=5, decimal_places=2, default=9.00)
    tax_included = models.BooleanField(_('Tax Included'), default=True)
    
    # Shipping Settings
    default_shipping_cost = models.DecimalField(_('Default Shipping Cost'), max_digits=10, decimal_places=0, default=0)
    free_shipping_threshold = models.DecimalField(_('Free Shipping Threshold'), max_digits=12, decimal_places=0, null=True, blank=True)
    
    # Order Settings
    min_order_amount = models.DecimalField(_('Min Order Amount'), max_digits=12, decimal_places=0, default=0)
    max_order_amount = models.DecimalField(_('Max Order Amount'), max_digits=12, decimal_places=0, null=True, blank=True)
    
    # User Settings
    allow_registration = models.BooleanField(_('Allow Registration'), default=True)
    require_email_verification = models.BooleanField(_('Require Email Verification'), default=True)
    require_phone_verification = models.BooleanField(_('Require Phone Verification'), default=False)
    allow_guest_checkout = models.BooleanField(_('Allow Guest Checkout'), default=False)
    
    # Review Settings
    allow_reviews = models.BooleanField(_('Allow Reviews'), default=True)
    require_purchase_to_review = models.BooleanField(_('Require Purchase to Review'), default=True)
    auto_approve_reviews = models.BooleanField(_('Auto Approve Reviews'), default=False)
    
    # Security Settings
    maintenance_mode = models.BooleanField(_('Maintenance Mode'), default=False)
    maintenance_message = models.TextField(_('Maintenance Message'), default='Site is under maintenance')
    enable_captcha = models.BooleanField(_('Enable Captcha'), default=True)
    
    # Notification Settings
    email_notifications = models.BooleanField(_('Email Notifications'), default=True)
    sms_notifications = models.BooleanField(_('SMS Notifications'), default=False)
    push_notifications = models.BooleanField(_('Push Notifications'), default=True)
    
    # Inventory Settings - اضافه شده
    default_warehouse = models.ForeignKey(Warehouse, on_delete=models.SET_NULL, null=True, blank=True, related_name='site_settings')
    enable_low_stock_alerts = models.BooleanField(_('Enable Low Stock Alerts'), default=True)
    low_stock_threshold_percentage = models.DecimalField(_('Low Stock Threshold (%)'), max_digits=5, decimal_places=2, default=20.00)
    enable_expiry_alerts = models.BooleanField(_('Enable Expiry Alerts'), default=True)
    expiry_alert_days = models.PositiveIntegerField(_('Expiry Alert Days'), default=30)
    auto_reorder_enabled = models.BooleanField(_('Auto Reorder Enabled'), default=False)
    auto_reorder_percentage = models.DecimalField(_('Auto Reorder Percentage'), max_digits=5, decimal_places=2, default=10.00)
    
    # SEO Settings
    google_analytics_id = models.CharField(_('Google Analytics ID'), max_length=50, blank=True)
    google_tag_manager_id = models.CharField(_('Google Tag Manager ID'), max_length=50, blank=True)
    facebook_pixel_id = models.CharField(_('Facebook Pixel ID'), max_length=50, blank=True)
    
    # API Settings
    google_maps_api_key = models.CharField(_('Google Maps API Key'), max_length=200, blank=True)
    
    created_at = models.DateTimeField(_('Created At'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Updated At'), auto_now=True)
    
    class Meta:
        verbose_name = _('Site Settings')
        verbose_name_plural = _('Site Settings')
    
    def __str__(self):
        return self.site_name

class ActivityLog(models.Model):
    """
    لاگ فعالیت‌های کاربران
    """
    ACTION_CHOICES = [
        ('login', _('Login')),
        ('logout', _('Logout')),
        ('register', _('Register')),
        ('order_created', _('Order Created')),
        ('order_updated', _('Order Updated')),
        ('payment_completed', _('Payment Completed')),
        ('product_viewed', _('Product Viewed')),
        ('product_added', _('Product Added')),
        ('product_updated', _('Product Updated')),
        ('search', _('Search')),
        ('review_added', _('Review Added')),
        ('wishlist_added', _('Wishlist Added')),
        ('cart_updated', _('Cart Updated')),
        ('profile_updated', _('Profile Updated')),
        ('password_changed', _('Password Changed')),
        ('email_verified', _('Email Verified')),
        ('phone_verified', _('Phone Verified')),
        ('inventory_moved', _('Inventory Moved')),  # اضافه شده
        ('inventory_adjusted', _('Inventory Adjusted')),  # اضافه شده
        ('purchase_order_created', _('Purchase Order Created')),  # اضافه شده
        ('low_stock_alert', _('Low Stock Alert')),  # اضافه شده
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name='activity_logs')
    action = models.CharField(_('Action'), max_length=50, choices=ACTION_CHOICES)
    description = models.TextField(_('Description'), null=True, blank=True)
    
    # Request Information
    ip_address = models.GenericIPAddressField(_('IP Address'), null=True, blank=True)
    user_agent = models.TextField(_('User Agent'), null=True, blank=True)
    request_method = models.CharField(_('Request Method'), max_length=10, null=True, blank=True)
    request_path = models.CharField(_('Request Path'), max_length=500, null=True, blank=True)
    
    # Additional Information
    object_type = models.CharField(_('Object Type'), max_length=50, null=True, blank=True)
    object_id = models.PositiveIntegerField(_('Object ID'), null=True, blank=True)
    object_repr = models.CharField(_('Object Representation'), max_length=200, null=True, blank=True)
    
    # Additional Data
    extra_data = models.JSONField(_('Extra Data'), null=True, blank=True)
    
    created_at = models.DateTimeField(_('Created At'), auto_now_add=True)
    
    class Meta:
        verbose_name = _('Activity Log')
        verbose_name_plural = _('Activity Logs')
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['user', 'action']),
            models.Index(fields=['ip_address']),
            models.Index(fields=['created_at']),
        ]
    
    def __str__(self):
        if self.user:
            return f"{self.user.username} - {self.action} at {self.created_at}"
        return f"Anonymous - {self.action} at {self.created_at}"

# ==============================================================================
# ADDITIONAL MODELS FOR ENHANCED FUNCTIONALITY
# ==============================================================================

class Banner(models.Model):
    """
    بنرهای سایت
    """
    BANNER_TYPES = [
        ('home', _('Home')),
        ('category', _('Category')),
        ('product', _('Product')),
        ('promotion', _('Promotion')),
        ('announcement', _('Announcement')),
    ]
    
    title = models.CharField(_('Title'), max_length=200)
    subtitle = models.CharField(_('Subtitle'), max_length=300, blank=True)
    image = models.ImageField(_('Image'), upload_to='banners/')
    mobile_image = models.ImageField(_('Mobile Image'), upload_to='banners/mobile/', null=True, blank=True)
    
    # Link
    link_url = models.URLField(_('Link URL'), null=True, blank=True)
    link_target = models.CharField(_('Link Target'), max_length=10, default='_self')
    
    # Display
    banner_type = models.CharField(_('Banner Type'), max_length=20, choices=BANNER_TYPES, default='home')
    position = models.CharField(_('Position'), max_length=50, null=True, blank=True)
    
    # Status
    is_active = models.BooleanField(_('Active'), default=True)
    start_date = models.DateTimeField(_('Start Date'), null=True, blank=True)
    end_date = models.DateTimeField(_('End Date'), null=True, blank=True)
    
    # Display Order
    sort_order = models.PositiveIntegerField(_('Sort Order'), default=0)
    
    created_at = models.DateTimeField(_('Created At'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Updated At'), auto_now=True)
    
    class Meta:
        verbose_name = _('Banner')
        verbose_name_plural = _('Banners')
        ordering = ['sort_order', '-created_at']
    
    def __str__(self):
        return self.title

class Testimonial(models.Model):
    """
    نظرات مشتریان
    """
    customer_name = models.CharField(_('Customer Name'), max_length=100)
    customer_email = models.EmailField(_('Customer Email'), null=True, blank=True)
    customer_avatar = models.ImageField(_('Customer Avatar'), upload_to='testimonials/', null=True, blank=True)
    
    content = models.TextField(_('Content'))
    rating = models.IntegerField(_('Rating'), choices=Review.RATING_CHOICES, default=5)
    
    # Customer Information
    company = models.CharField(_('Company'), max_length=100, blank=True)
    position = models.CharField(_('Position'), max_length=100, blank=True)
    
    # Status
    is_active = models.BooleanField(_('Active'), default=True)
    is_featured = models.BooleanField(_('Featured'), default=False)
    
    # Display Order
    sort_order = models.PositiveIntegerField(_('Sort Order'), default=0)
    
    created_at = models.DateTimeField(_('Created At'), auto_now_add=True)
    
    class Meta:
        verbose_name = _('Testimonial')
        verbose_name_plural = _('Testimonials')
        ordering = ['sort_order', '-created_at']
    
    def __str__(self):
        return f"Testimonial by {self.customer_name}"

class FAQ(models.Model):
    """
    سوالات متداول
    """
    CATEGORY_CHOICES = [
        ('general', _('General')),
        ('orders', _('Orders')),
        ('payments', _('Payments')),
        ('shipping', _('Shipping')),
        ('returns', _('Returns')),
        ('account', _('Account')),
        ('products', _('Products')),
        ('sellers', _('Sellers')),
        ('inventory', _('Inventory')),  # اضافه شده
    ]
    
    question = models.CharField(_('Question'), max_length=300)
    answer = models.TextField(_('Answer'))
    category = models.CharField(_('Category'), max_length=20, choices=CATEGORY_CHOICES, default='general')
    
    # Status
    is_active = models.BooleanField(_('Active'), default=True)
    is_featured = models.BooleanField(_('Featured'), default=False)
    
    # Display Order
    sort_order = models.PositiveIntegerField(_('Sort Order'), default=0)
    
    # SEO
    slug = models.SlugField(_('Slug'), unique=True, allow_unicode=True)
    
    created_at = models.DateTimeField(_('Created At'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Updated At'), auto_now=True)
    
    class Meta:
        verbose_name = _('FAQ')
        verbose_name_plural = _('FAQs')
        ordering = ['category', 'sort_order', 'question']
    
    def __str__(self):
        return self.question
