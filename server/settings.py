# settings.py - تنظیمات کامل فروشگاه فارسی با جازمین

import os
from pathlib import Path

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

# ==============================================================================
# SECURITY SETTINGS
# ==============================================================================
SECRET_KEY = 'django-insecure-your-secret-key-here-change-in-production'
DEBUG = True
ALLOWED_HOSTS = ['localhost', '127.0.0.1', '0.0.0.0']

# ==============================================================================
# APPLICATION DEFINITION
# ==============================================================================
INSTALLED_APPS = [
        'jazzmin',
    # Django Apps
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    # "debug_toolbar",
    
    # Third Party Apps - جازمین برای ظاهر زیبا

    
    # Local Apps - اضافه کردن اپلیکیشن فروشگاه
    # 'shop',  # نام اپلیکیشن شما
    'shop'
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.locale.LocaleMiddleware',  # برای پشتیبانی از زبان‌ها
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
    # 'debug_toolbar.middleware.DebugToolbarMiddleware',
]

ROOT_URLCONF = 'server.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
                'django.template.context_processors.static',
                'django.template.context_processors.media',
            ],
        },
    },
]

WSGI_APPLICATION = 'server.wsgi.application'

# ==============================================================================
# DATABASE
# ==============================================================================
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# ==============================================================================
# INTERNATIONALIZATION & LOCALIZATION - تنظیمات زبان فارسی
# ==============================================================================
LANGUAGE_CODE = 'fa-ir'  # زبان فارسی
TIME_ZONE = 'Asia/Tehran'  # زمان تهران
USE_I18N = True  # فعال‌سازی بین‌المللی‌سازی
USE_TZ = True   # استفاده از زمان‌بندی

# زبان‌های پشتیبانی شده
LANGUAGES = [
    ('fa', 'فارسی'),
    ('en', 'English'),
]

# تنظیمات localization برای فارسی
USE_L10N = True
USE_THOUSAND_SEPARATOR = True
THOUSAND_SEPARATOR = ','
DECIMAL_SEPARATOR = '.'

# ==============================================================================
# STATIC FILES SETTINGS
# ==============================================================================
STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
STATICFILES_DIRS = [
    BASE_DIR / 'static',
]

# Media files
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# ==============================================================================
# AUTHENTICATION SETTINGS
# ==============================================================================
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]

# تنظیمات مدل کاربر سفارشی
AUTH_USER_MODEL = 'shop.User'  # اگر مدل کاربر سفارشی دارید

# ==============================================================================
# EMAIL SETTINGS
# ==============================================================================
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-email@gmail.com'
EMAIL_HOST_PASSWORD = 'your-app-password'
DEFAULT_FROM_EMAIL = 'your-email@gmail.com'

# ==============================================================================
# SESSIONS AND SECURITY
# ==============================================================================
SESSION_ENGINE = 'django.contrib.sessions.backends.db'
SESSION_COOKIE_AGE = 86400  # 24 hours
SESSION_SAVE_EVERY_REQUEST = True

# Security settings
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_TYPE_NOSNIFF = True
X_FRAME_OPTIONS = 'DENY'

# ==============================================================================
# LOGGING
# ==============================================================================
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'file': {
            'level': 'INFO',
            'class': 'logging.FileHandler',
            'filename': BASE_DIR / 'django.log',
        },
        'console': {
            'level': 'DEBUG',
            'class': 'logging.StreamHandler',
        },
    },
    'loggers': {
        'django': {
            'handlers': ['file', 'console'],
            'level': 'INFO',
            'propagate': True,
        },
        'shop': {
            'handlers': ['file', 'console'],
            'level': 'DEBUG',
            'propagate': True,
        },
    },
}

# ==============================================================================
# CUSTOM SETTINGS FOR IRANIAN SHOP
# ==============================================================================
# تنظیمات مربوط به فروشگاه ایرانی
IRANIAN_SETTINGS = {
    'currency': 'IRT',  # ریال ایران
    'currency_symbol': 'ریال',
    'date_format': 'Y/m/d',
    'time_format': 'H:i',
    'decimal_places': 0,
    'thousand_separator': ',',
    'rtl_direction': True,
}

# تنظیمات پرداخت
PAYMENT_SETTINGS = {
    'zarinpal': {
        'merchant_id': 'your-merchant-id',
        'callback_url': '/payment/zarinpal/callback/',
        'sandbox': True,
    },
    'idpay': {
        'api_key': 'your-api-key',
        'callback_url': '/payment/idpay/callback/',
        'sandbox': True,
    },
}

# ==============================================================================
# DEVELOPMENT SETTINGS
# ==============================================================================
if DEBUG:
    # Added for Jazzmin development
    INTERNAL_IPS = ['127.0.0.1']
    
    # Email backend for development
    EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
JAZZMIN_UI_TWEAKS = {
    "css": {
        "all": ["css/custom_admin.css"]
    }
}
JAZZMIN_SETTINGS = {
    # عنوان سایت
    "site_title": "management",
    "site_header": "admin panle",
    "site_brand": "diara",
    "site_logo": "images/icon.png",  # یا مسیر لوگو: "images/logo.png"
    "login_logo": None,
    "login_logo_dark": None,
    "site_logo_classes": "img-circle",
    "site_icon": None,
    
    # متن خوشامدگویی
    "welcome_sign": "welcom to admin panel",
    "copyright": "copy right 2025©",
    
    # جستجو در header
    "search_model": ["auth.User", "auth.Group"],
    
    # لینک‌های کاربر در header
    "user_avatar": None,
    
    ############
    # Top Menu #
    ############
    
    # لینک‌های بالای صفحه
    "topmenu_links": [
        {"name": "خانه", "url": "admin:index", "permissions": ["auth.view_user"]},
        {"name": "پشتیبانی", "url": "https://github.com/farridav/django-jazzmin/issues", "new_window": True},
        {"model": "auth.User"},
    ],

    #############
    # User Menu #
    #############

    # منوی کاربر در header
    "usermenu_links": [
        {"name": "پشتیبانی", "url": "https://github.com/farridav/django-jazzmin/issues", "new_window": True},
        {"model": "auth.user"}
    ],

    #############
    # Side Menu #
    #############

    # نمایش sidebar
    "show_sidebar": True,
    "navigation_expanded": True,
    "hide_apps": [],
    "hide_models": [
        "auth.group"
    ],
    
    # ترتیب app ها در sidebar
    "order_with_respect_to": ["auth", "books", "books.author", "books.book"],
    
    # آیکون‌های سفارشی برای app ها و model ها
    
    # آیکون‌های پیش‌فرض
    "default_icon_parents": "fas fa-chevron-circle-right",
    "default_icon_children": "fas fa-circle",

    #################
    # Related Modal #
    #################
    "related_modal_active": False,

    #############
    # UI Tweaks #
    #############
    
    # سفارشی‌سازی ظاهری
    "custom_css": "admin/css/jazzmin_all.css",
    "custom_js": "admin/js/custom_jazzmin.js",
    
    # استفاده از Google Fonts
    "use_google_fonts_cdn": True,
    
    # نمایش multi-level sidebar
    "show_ui_builder": True,
    
    ###############
    # Change view #
    ###############
    
    # تنظیمات صفحه ویرایش
    "changeform_format": "horizontal_tabs",
    "changeform_format_overrides": {"auth.user": "collapsible", "auth.group": "vertical_tabs"},
    
    # Language chooser
    "language_chooser": False,

    "icons": {
        "shop.activitylog": "fa-regular fa-file-lines",
        "shop.address": "fa-solid fa-location-dot",
        "shop.banner": "fa-regular fa-flag",
        "shop.brand": "fa-regular fa-copyright",
        "shop.cartitem": "fa-solid fa-cart-plus",
        "shop.cart": "fa-solid fa-cart-shopping",
        "shop.category": "fa-solid fa-list",
        "shop.couponusage": "fa-solid fa-clipboard-check",
        "shop.coupon": "fa-solid fa-ticket",
        "shop.faq": "fa-regular fa-circle-question",
        "shop.couponusage": "fa-solid fa-clipboard-check",
        "shop.couponusage": "fa-solid fa-clipboard-check",
        "shop.couponusage": "fa-solid fa-clipboard-check",
        "shop.couponusage": "fa-solid fa-clipboard-check",
        "shop.couponusage": "fa-solid fa-clipboard-check",
        "shop.couponusage": "fa-solid fa-clipboard-check",
        "shop.couponusage": "fa-solid fa-clipboard-check",
        "reports.loadingreport":  "fa-duotone fa-solid fa-file-chart-column",
        "admin:index" : "fa-doutone gauge-max",
        "organizations.organization": "fa-duotone fa-solid fa-sitemap",
        "organizations.company": "fa-duotone fa-solid fa-buildings",
        "auth.group": "fa-duotone fa-regular fa-users-medical",


    }

}


JAZZMIN_UI_TWEAKS = {
    "navbar_small_text": False,
    "footer_small_text": False,
    "body_small_text": False,
    "brand_small_text": False,
    # "brand_colour": "navbar-white",
    "accent": "accent-primary",
    "navbar": "navbar-white navbar-light",
    "no_navbar_border": False,
    "navbar_fixed": False,
    "layout_boxed": False,
    "footer_fixed": False,
    "sidebar_fixed": False,
    "sidebar": "sidebar-dark-primary",
    "sidebar_nav_small_text": False,
    "sidebar_disable_expand": False,
    "sidebar_nav_child_indent": False,
    "sidebar_nav_compact_style": False,
    "sidebar_nav_legacy_style": False,
    "sidebar_nav_flat_style": False,
    "theme": "default",
    "dark_mode_theme": None,
    "button_classes": {
        "primary": "btn-primary",
        "secondary": "btn-secondary",
        "info": "btn-info",
        "warning": "btn-warning",
        "danger": "btn-danger",
        "success": "btn-success"
    },
    "actions_sticky_top": False
}


# ==============================================================================
# PRODUCTION SETTINGS
# ==============================================================================
if not DEBUG:
    # Security settings for production
    SECURE_SSL_REDIRECT = True
    SECURE_HSTS_SECONDS = 31536000
    SECURE_HSTS_INCLUDE_SUBDOMAINS = True
    SECURE_HSTS_PRELOAD = True
    
    # Session settings
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
    SESSION_COOKIE_HTTPONLY = True
    CSRF_COOKIE_HTTPONLY = True