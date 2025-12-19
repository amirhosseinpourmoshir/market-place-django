# admin.py

from django.contrib import admin
from django.utils.html import format_html
from django.db.models import Sum, Count, Q
from django.utils import timezone
from django.urls import reverse
from django.utils.safestring import mark_safe
from django.contrib.admin import SimpleListFilter
from django.core.exceptions import ValidationError
import json

from .models import (
    # User Models
    User, UserProfile, Address,
    
    # Seller Models
    SellerProfile,
    
    # Warehouse Models
    Warehouse, StorageLocation,
    
    # Category and Brand Models
    Category, Brand,
    
    # Product Models
    Product, ProductImage, ProductVariant, ProductAttribute, 
    ProductAttributeValue, ProductTag, Tag,
    
    # Inventory Models
    Inventory, StockMovement, StockAdjustment, StockAdjustmentItem,
    PurchaseOrder, PurchaseOrderItem, StockReorder, StockReorderItem,
    InventoryReport, InventoryAlert,
    
    # Cart Models
    Cart, CartItem,
    
    # Order Models
    Order, OrderItem,
    
    # Payment Models
    Payment, Refund,
    
    # Shipping Models
    ShippingMethod, Shipment, TrackingEvent,
    
    # Wishlist Models
    Wishlist, WishlistItem,
    
    # Coupon Models
    Coupon, CouponUsage,
    
    # Review Models
    Review, ReviewMedia, ReviewHelpful,
    
    # Notification Models
    Notification, NotificationTemplate,
    
    # Settings and Utility Models
    SiteSettings, ActivityLog, Banner, Testimonial, FAQ
)

# ==============================================================================
# USER ADMIN
# ==============================================================================

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ['username', 'email', 'user_type', 'is_active', 'is_verified', 'date_joined']
    list_filter = ['user_type', 'is_active', 'is_verified', 'email_verified', 'phone_verified', 'gender']
    search_fields = ['username', 'email', 'first_name', 'last_name', 'phone_number', 'national_code']
    ordering = ['-date_joined']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('username', 'email', 'password', 'user_type', 'first_name', 'last_name')
        }),
        ('Personal Details', {
            'fields': ('phone_number', 'national_code', 'birth_date', 'gender', 'avatar', 'bio', 'location', 'website')
        }),
        ('Verification', {
            'fields': ('is_active', 'is_verified', 'email_verified', 'phone_verified', 'is_active_seller', 'two_factor_enabled')
        }),
        ('Two Factor Authentication', {
            'fields': ('two_factor_secret',),
            'classes': ('collapse',)
        }),
        ('Permissions', {
            'fields': ('is_staff', 'is_superuser', 'groups', 'user_permissions'),
            'classes': ('collapse',)
        }),
        ('Important Dates', {
            'fields': ('last_login', 'date_joined'),
            'classes': ('collapse',)
        }),
    )
    
    readonly_fields = ['date_joined', 'last_login']

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'company', 'job_title', 'language', 'currency']
    list_filter = ['language', 'currency', 'notification_email', 'notification_sms', 'notification_push']
    search_fields = ['user__username', 'user__email', 'company', 'job_title']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('user', 'company', 'job_title')
        }),
        ('Social Media', {
            'fields': ('social_twitter', 'social_linkedin', 'social_instagram', 'social_facebook', 'social_telegram'),
            'classes': ('collapse',)
        }),
        ('Notification Preferences', {
            'fields': ('notification_email', 'notification_sms', 'notification_push')
        }),
        ('Preferences', {
            'fields': ('language', 'timezone', 'currency')
        }),
        ('Privacy', {
            'fields': ('profile_public', 'show_email', 'show_phone')
        }),
    )

@admin.register(Address)
class AddressAdmin(admin.ModelAdmin):
    list_display = ['user', 'title', 'address_type', 'city', 'is_default', 'is_active']
    list_filter = ['address_type', 'is_default', 'is_active', 'province', 'city']
    search_fields = ['user__username', 'user__email', 'title', 'first_name', 'last_name', 'city', 'postal_code']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('user', 'title', 'address_type', 'is_default', 'is_active')
        }),
        ('Personal Information', {
            'fields': ('first_name', 'last_name', 'company_name')
        }),
        ('Contact', {
            'fields': ('phone', 'email')
        }),
        ('Address Details', {
            'fields': ('province', 'city', 'postal_code', 'address')
        }),
        ('Location Coordinates', {
            'fields': ('latitude', 'longitude'),
            'classes': ('collapse',)
        }),
        ('Additional Information', {
            'fields': ('building_number', 'unit_number', 'landmark'),
            'classes': ('collapse',)
        }),
    )

# ==============================================================================
# SELLER ADMIN
# ==============================================================================

@admin.register(SellerProfile)
class SellerProfileAdmin(admin.ModelAdmin):
    list_display = ['business_name', 'seller_code', 'seller_type', 'status', 'user', 'verified_at']
    list_filter = ['seller_type', 'status', 'verified_at', 'created_at']
    search_fields = ['business_name', 'seller_code', 'user__username', 'user__email', 'company_name']
    ordering = ['-created_at']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('user', 'seller_code', 'seller_type', 'status', 'business_name', 'business_description', 'business_license')
        }),
        ('Individual Information', {
            'fields': ('first_name', 'last_name', 'father_name'),
            'classes': ('collapse',)
        }),
        ('Company Information', {
            'fields': ('company_name', 'company_registration_number', 'economic_code', 'national_id'),
            'classes': ('collapse',)
        }),
        ('Contact Information', {
            'fields': ('address', 'city', 'province', 'postal_code', 'phone', 'mobile', 'email', 'website')
        }),
        ('Bank Information', {
            'fields': ('bank_name', 'account_number', 'sheba_number', 'card_number'),
            'classes': ('collapse',)
        }),
        ('Customer Access', {
            'fields': ('can_view_customers', 'can_contact_customers', 'can_export_customers', 'customer_access_level')
        }),
        ('Financial Settings', {
            'fields': ('commission_rate', 'payment_terms', 'credit_limit')
        }),
        ('Shipping Settings', {
            'fields': ('shipping_methods', 'free_shipping_threshold'),
            'classes': ('collapse',)
        }),
        ('Store Settings', {
            'fields': ('store_name', 'store_description', 'store_logo', 'store_banner'),
            'classes': ('collapse',)
        }),
        ('Performance Metrics', {
            'fields': ('total_sales', 'total_orders', 'average_rating', 'response_time'),
            'classes': ('collapse',)
        }),
        ('Verification', {
            'fields': ('verified_at', 'verified_by', 'rejection_reason')
        }),
    )
    
    readonly_fields = ['seller_code', 'verified_at']

# ==============================================================================
# WAREHOUSE ADMIN
# ==============================================================================

@admin.register(Warehouse)
class WarehouseAdmin(admin.ModelAdmin):
    list_display = ['name', 'code', 'warehouse_type', 'city', 'status', 'priority']
    list_filter = ['warehouse_type', 'status', 'country', 'province', 'city']
    search_fields = ['name', 'code', 'city', 'manager_name']
    ordering = ['priority', 'name']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'code', 'warehouse_type', 'status', 'priority')
        }),
        ('Location Information', {
            'fields': ('address', 'city', 'province', 'postal_code', 'country')
        }),
        ('Contact Information', {
            'fields': ('phone', 'email', 'manager_name', 'manager_phone')
        }),
        ('Warehouse Details', {
            'fields': ('total_area', 'storage_area', 'temperature_controlled', 'has_security')
        }),
        ('Operating Hours', {
            'fields': ('working_hours',),
            'classes': ('collapse',)
        }),
        ('Seller Access', {
            'fields': ('sellers',)
        }),
    )

@admin.register(StorageLocation)
class StorageLocationAdmin(admin.ModelAdmin):
    list_display = ['code', 'name', 'warehouse', 'location_type', 'zone', 'is_active', 'priority']
    list_filter = ['location_type', 'is_active', 'is_reserved', 'warehouse', 'zone']
    search_fields = ['code', 'name', 'warehouse__name', 'zone', 'aisle', 'bay']
    ordering = ['warehouse', 'zone', 'aisle', 'bay', 'level', 'position']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('warehouse', 'code', 'name', 'location_type', 'is_active', 'is_reserved', 'priority')
        }),
        ('Location Details', {
            'fields': ('zone', 'aisle', 'bay', 'level', 'position')
        }),
        ('Capacity', {
            'fields': ('max_weight', 'max_volume', 'current_weight', 'current_volume')
        }),
        ('Special Requirements', {
            'fields': ('temperature_min', 'temperature_max', 'humidity_min', 'humidity_max'),
            'classes': ('collapse',)
        }),
    )

# ==============================================================================
# CATEGORY AND BRAND ADMIN
# ==============================================================================

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'parent', 'level', 'is_active', 'is_featured', 'product_count', 'sort_order']
    list_filter = ['is_active', 'is_featured', 'show_in_menu', 'show_in_home', 'level']
    search_fields = ['name', 'slug', 'description']
    ordering = ['sort_order', 'name']
    prepopulated_fields = {'slug': ('name',)}
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'slug', 'parent', 'level', 'description')
        }),
        ('Media', {
            'fields': ('image', 'icon', 'banner')
        }),
        ('Display Settings', {
            'fields': ('is_active', 'is_featured', 'sort_order', 'show_in_menu', 'show_in_home')
        }),
        ('SEO', {
            'fields': ('meta_title', 'meta_description', 'meta_keywords'),
            'classes': ('collapse',)
        }),
        ('Statistics', {
            'fields': ('product_count',),
            'classes': ('collapse',)
        }),
    )
    
    readonly_fields = ['level']

@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ['name', 'is_active', 'is_featured', 'sort_order']
    list_filter = ['is_active', 'is_featured']
    search_fields = ['name', 'slug', 'description']
    ordering = ['sort_order', 'name']
    prepopulated_fields = {'slug': ('name',)}
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'slug', 'description', 'is_active', 'is_featured', 'sort_order')
        }),
        ('Media', {
            'fields': ('logo', 'banner')
        }),
        ('Contact', {
            'fields': ('website',),
            'classes': ('collapse',)
        }),
        ('Social Media', {
            'fields': ('social_instagram', 'social_twitter', 'social_facebook'),
            'classes': ('collapse',)
        }),
        ('SEO', {
            'fields': ('meta_title', 'meta_description'),
            'classes': ('collapse',)
        }),
    )

# ==============================================================================
# PRODUCT ADMIN
# ==============================================================================

class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1
    fields = ['image', 'alt_text', 'title', 'is_main', 'sort_order']

class ProductVariantInline(admin.TabularInline):
    model = ProductVariant
    extra = 1
    fields = ['name', 'sku', 'price', 'sale_price', 'stock_quantity', 'color', 'size', 'is_active', 'sort_order']

class ProductAttributeValueInline(admin.TabularInline):
    model = ProductAttributeValue
    extra = 1
    fields = ['attribute', 'value']

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['title', 'seller', 'category', 'brand', 'product_type', 'status', 'stock_status', 'price', 'is_featured']
    list_filter = ['product_type', 'status', 'condition', 'is_featured', 'is_digital', 'is_virtual', 'stock_status', 'seller', 'category', 'brand']
    search_fields = ['title', 'slug', 'sku', 'barcode', 'mpn', 'gtin', 'description']
    ordering = ['-created_at']
    prepopulated_fields = {'slug': ('title',)}
    inlines = [ProductImageInline, ProductVariantInline, ProductAttributeValueInline]
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'slug', 'uuid', 'product_type', 'seller', 'category', 'brand', 'description', 'short_description')
        }),
        ('Identification', {
            'fields': ('sku', 'barcode', 'mpn', 'gtin')
        }),
        ('Pricing', {
            'fields': ('price', 'sale_price', 'cost_price', 'tax_class', 'tax_status')
        }),
        ('Inventory', {
            'fields': ('stock_quantity', 'min_stock_level', 'max_stock_level', 'reorder_point', 'reorder_quantity', 
                      'track_inventory', 'allow_backorders', 'stock_status')
        }),
        ('Shipping', {
            'fields': ('weight', 'length', 'width', 'height', 'shipping_class')
        }),
        ('Product Status', {
            'fields': ('condition', 'status', 'is_featured', 'is_digital', 'is_virtual')
        }),
        ('Additional Information', {
            'fields': ('warranty', 'origin', 'material', 'color', 'size'),
            'classes': ('collapse',)
        }),
        ('SEO', {
            'fields': ('meta_title', 'meta_description', 'meta_keywords'),
            'classes': ('collapse',)
        }),
        ('Time Tracking', {
            'fields': ('published_at',),
            'classes': ('collapse',)
        }),
    )
    
    readonly_fields = ['uuid']

@admin.register(ProductImage)
class ProductImageAdmin(admin.ModelAdmin):
    list_display = ['product', 'alt_text', 'is_main', 'sort_order', 'created_at']
    list_filter = ['is_main', 'created_at']
    search_fields = ['product__title', 'alt_text', 'title']
    ordering = ['sort_order']

@admin.register(ProductVariant)
class ProductVariantAdmin(admin.ModelAdmin):
    list_display = ['product', 'name', 'sku', 'stock_quantity', 'price', 'is_active']
    list_filter = ['is_active', 'color', 'size']
    search_fields = ['product__title', 'name', 'sku']
    ordering = ['product', 'sort_order']

@admin.register(ProductAttribute)
class ProductAttributeAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'attribute_type', 'is_required', 'is_filterable', 'sort_order']
    list_filter = ['attribute_type', 'is_required', 'is_filterable', 'is_searchable']
    search_fields = ['name', 'slug', 'description']
    ordering = ['sort_order', 'name']
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ['name', 'is_active', 'created_at']
    list_filter = ['is_active']
    search_fields = ['name', 'slug', 'description']
    ordering = ['name']
    prepopulated_fields = {'slug': ('name',)}

# ==============================================================================
# INVENTORY ADMIN
# ==============================================================================

class StockMovementInline(admin.TabularInline):
    model = StockMovement
    extra = 0
    fields = ['movement_type', 'quantity', 'quantity_before', 'quantity_after', 'reference_type', 'reference_number', 'created_at']
    readonly_fields = ['created_at']
    can_delete = False

@admin.register(Inventory)
class InventoryAdmin(admin.ModelAdmin):
    list_display = ['product', 'variant', 'warehouse', 'storage_location', 'quantity_on_hand', 'quantity_reserved', 
                   'quantity_available', 'quality_status', 'batch_number']
    list_filter = ['warehouse', 'quality_status', 'product', 'batch_number']
    search_fields = ['product__title', 'product__sku', 'batch_number', 'lot_number', 'serial_number']
    ordering = ['warehouse', 'product']
    inlines = [StockMovementInline]
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('product', 'variant', 'warehouse', 'storage_location', 'is_active')
        }),
        ('Stock Information', {
            'fields': ('quantity_on_hand', 'quantity_reserved', 'quantity_available', 'quantity_on_order')
        }),
        ('Batch/Lot Information', {
            'fields': ('batch_number', 'lot_number', 'serial_number'),
            'classes': ('collapse',)
        }),
        ('Date Information', {
            'fields': ('manufacture_date', 'expiry_date', 'received_date'),
            'classes': ('collapse',)
        }),
        ('Cost Information', {
            'fields': ('unit_cost', 'total_cost'),
            'classes': ('collapse',)
        }),
        ('Quality Control', {
            'fields': ('quality_status', 'inspection_date', 'inspected_by')
        }),
        ('Additional Information', {
            'fields': ('notes',),
            'classes': ('collapse',)
        }),
    )

@admin.register(StockMovement)
class StockMovementAdmin(admin.ModelAdmin):
    list_display = ['inventory', 'movement_type', 'quantity', 'reference_type', 'reference_number', 'created_by', 'created_at']
    list_filter = ['movement_type', 'reference_type', 'from_warehouse', 'to_warehouse', 'created_at']
    search_fields = ['inventory__product__title', 'reference_number', 'notes']
    ordering = ['-created_at']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('inventory', 'movement_type', 'quantity', 'quantity_before', 'quantity_after')
        }),
        ('Reference Information', {
            'fields': ('reference_type', 'reference_id', 'reference_number')
        }),
        ('Cost Information', {
            'fields': ('unit_cost', 'total_cost')
        }),
        ('Transfer Information', {
            'fields': ('from_warehouse', 'to_warehouse', 'from_location', 'to_location'),
            'classes': ('collapse',)
        }),
        ('Quality Information', {
            'fields': ('quality_notes', 'inspector_name'),
            'classes': ('collapse',)
        }),
        ('Notes and Reason', {
            'fields': ('notes', 'reason'),
            'classes': ('collapse',)
        }),
        ('Approval', {
            'fields': ('approved_by', 'approved_at'),
            'classes': ('collapse',)
        }),
        ('Tracking', {
            'fields': ('created_by',)
        }),
    )

class StockAdjustmentItemInline(admin.TabularInline):
    model = StockAdjustmentItem
    extra = 1
    fields = ['inventory', 'system_quantity', 'actual_quantity', 'quantity_difference', 'unit_cost', 'total_value_change', 'notes']

@admin.register(StockAdjustment)
class StockAdjustmentAdmin(admin.ModelAdmin):
    list_display = ['adjustment_number', 'adjustment_type', 'status', 'warehouse', 'total_value_change', 'requested_by', 'created_at']
    list_filter = ['adjustment_type', 'status', 'warehouse', 'created_at']
    search_fields = ['adjustment_number', 'title', 'description']
    ordering = ['-created_at']
    inlines = [StockAdjustmentItemInline]
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('adjustment_number', 'adjustment_type', 'status', 'title', 'description', 'reason')
        }),
        ('Warehouse', {
            'fields': ('warehouse',)
        }),
        ('Financial Impact', {
            'fields': ('total_value_change',)
        }),
        ('Approval', {
            'fields': ('requested_by', 'approved_by', 'approved_at', 'rejection_reason')
        }),
        ('Processing', {
            'fields': ('processed_by', 'processed_at'),
            'classes': ('collapse',)
        }),
    )
    
    readonly_fields = ['adjustment_number']

class PurchaseOrderItemInline(admin.TabularInline):
    model = PurchaseOrderItem
    extra = 1
    fields = ['product', 'variant', 'quantity', 'unit_price', 'total_price', 'quantity_received', 'quantity_remaining']

@admin.register(PurchaseOrder)
class PurchaseOrderAdmin(admin.ModelAdmin):
    list_display = ['order_number', 'supplier', 'receiving_warehouse', 'status', 'total_amount', 'order_date', 'expected_date']
    list_filter = ['status', 'receiving_warehouse', 'order_date', 'expected_date']
    search_fields = ['order_number', 'supplier', 'supplier_email', 'supplier_phone']
    ordering = ['-created_at']
    inlines = [PurchaseOrderItemInline]
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('order_number', 'supplier', 'supplier_email', 'supplier_phone', 'receiving_warehouse', 'status')
        }),
        ('Financial', {
            'fields': ('subtotal', 'tax_amount', 'shipping_cost', 'total_amount')
        }),
        ('Dates', {
            'fields': ('expected_date', 'received_date')
        }),
        ('Notes', {
            'fields': ('notes', 'internal_notes'),
            'classes': ('collapse',)
        }),
        ('Created by', {
            'fields': ('created_by',)
        }),
    )
    
    readonly_fields = ['order_number']

@admin.register(StockReorder)
class StockReorderAdmin(admin.ModelAdmin):
    list_display = ['reorder_number', 'warehouse', 'supplier', 'status', 'total_amount', 'order_date', 'expected_date']
    list_filter = ['status', 'warehouse', 'order_date', 'expected_date']
    search_fields = ['reorder_number', 'supplier']
    ordering = ['-created_at']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('reorder_number', 'warehouse', 'supplier', 'status')
        }),
        ('Financial', {
            'fields': ('total_amount',)
        }),
        ('Dates', {
            'fields': ('expected_date', 'received_date')
        }),
        ('Notes', {
            'fields': ('notes',)
        }),
        ('Created by', {
            'fields': ('created_by',)
        }),
    )
    
    readonly_fields = ['reorder_number']

@admin.register(InventoryReport)
class InventoryReportAdmin(admin.ModelAdmin):
    list_display = ['report_number', 'report_type', 'warehouse', 'title', 'start_date', 'end_date', 'is_completed', 'generated_at']
    list_filter = ['report_type', 'warehouse', 'is_completed', 'generated_at']
    search_fields = ['report_number', 'title', 'description']
    ordering = ['-created_at']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('report_number', 'report_type', 'title', 'description')
        }),
        ('Date Range', {
            'fields': ('start_date', 'end_date')
        }),
        ('Warehouse', {
            'fields': ('warehouse',)
        }),
        ('Report Data', {
            'fields': ('total_products', 'total_value', 'low_stock_items', 'out_of_stock_items', 'movements_count')
        }),
        ('Report File', {
            'fields': ('report_file',)
        }),
        ('Status', {
            'fields': ('is_completed', 'generated_at', 'generated_by')
        }),
    )
    
    readonly_fields = ['report_number', 'generated_at']

@admin.register(InventoryAlert)
class InventoryAlertAdmin(admin.ModelAdmin):
    list_display = ['alert_type', 'priority', 'status', 'product', 'warehouse', 'current_quantity', 'triggered_at']
    list_filter = ['alert_type', 'priority', 'status', 'warehouse', 'triggered_at']
    search_fields = ['product__title', 'title', 'message']
    ordering = ['-triggered_at']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('alert_type', 'priority', 'status', 'title', 'message')
        }),
        ('Reference Information', {
            'fields': ('inventory', 'product', 'variant', 'warehouse')
        }),
        ('Alert Details', {
            'fields': ('current_quantity', 'threshold_value')
        }),
        ('Dates', {
            'fields': ('acknowledged_at', 'resolved_at')
        }),
        ('Assigned To', {
            'fields': ('assigned_to', 'acknowledged_by', 'resolved_by')
        }),
        ('Notes', {
            'fields': ('notes', 'resolution_notes'),
            'classes': ('collapse',)
        }),
        ('Notification', {
            'fields': ('notification_sent', 'notification_sent_at'),
            'classes': ('collapse',)
        }),
    )

# ==============================================================================
# CART ADMIN
# ==============================================================================

class CartItemInline(admin.TabularInline):
    model = CartItem
    extra = 0
    fields = ['product', 'variant', 'quantity', 'unit_price', 'total_price', 'created_at']
    readonly_fields = ['created_at']

@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ['user_or_session', 'coupon', 'total_amount', 'is_active', 'is_abandoned', 'created_at']
    list_filter = ['is_active', 'is_abandoned', 'created_at']
    search_fields = ['user__username', 'user__email', 'session_key']
    ordering = ['-created_at']
    inlines = [CartItemInline]
    
    fieldsets = (
        ('Cart Information', {
            'fields': ('user', 'session_key', 'coupon', 'discount_amount')
        }),
        ('Calculated Fields', {
            'fields': ('subtotal', 'tax_amount', 'shipping_cost', 'total_amount')
        }),
        ('Status', {
            'fields': ('is_active', 'is_abandoned')
        }),
        ('Time Tracking', {
            'fields': ('expires_at',),
            'classes': ('collapse',)
        }),
    )
    
    def user_or_session(self, obj):
        if obj.user:
            return obj.user.username
        return f"Guest ({obj.session_key[:8]}...)"
    user_or_session.short_description = 'User/Session'

@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display = ['cart', 'product', 'variant', 'quantity', 'unit_price', 'total_price']
    list_filter = ['created_at']
    search_fields = ['cart__user__username', 'product__title']
    ordering = ['-created_at']

# ==============================================================================
# ORDER ADMIN
# ==============================================================================

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0
    fields = ['product', 'variant', 'quantity', 'unit_price', 'total_price', 'quantity_fulfilled', 'status']
    readonly_fields = ['total_price']

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['order_number', 'customer', 'seller', 'warehouse', 'status', 'payment_status', 'total_amount', 'created_at']
    list_filter = ['status', 'payment_status', 'warehouse', 'inventory_reserved', 'inventory_fulfilled', 'created_at']
    search_fields = ['order_number', 'customer__username', 'customer__email', 'seller__business_name']
    ordering = ['-created_at']
    inlines = [OrderItemInline]
    
    fieldsets = (
        ('Order Information', {
            'fields': ('order_number', 'customer', 'seller', 'warehouse', 'status', 'payment_status')
        }),
        ('Shipping Information', {
            'fields': ('shipping_address', 'billing_address', 'shipping_method')
        }),
        ('Financial Information', {
            'fields': ('subtotal', 'tax_amount', 'shipping_cost', 'discount_amount', 'total_amount', 'coupon')
        }),
        ('Tracking', {
            'fields': ('tracking_code',)
        }),
        ('Inventory Status', {
            'fields': ('inventory_reserved', 'inventory_reserved_at', 'inventory_fulfilled', 'inventory_fulfilled_at')
        }),
        ('Notes', {
            'fields': ('notes', 'admin_notes', 'seller_notes'),
            'classes': ('collapse',)
        }),
        ('Time Tracking', {
            'fields': ('paid_at', 'processed_at', 'packed_at', 'shipped_at', 'delivered_at', 'cancelled_at'),
            'classes': ('collapse',)
        }),
        ('Additional Information', {
            'fields': ('ip_address', 'user_agent', 'currency', 'language'),
            'classes': ('collapse',)
        }),
    )
    
    readonly_fields = ['order_number', 'inventory_reserved_at', 'inventory_fulfilled_at']

@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ['order', 'product_title', 'quantity', 'unit_price', 'total_price', 'quantity_fulfilled', 'status']
    list_filter = ['status', 'created_at']
    search_fields = ['order__order_number', 'product_title', 'product_sku']
    ordering = ['-created_at']

# ==============================================================================
# PAYMENT ADMIN
# ==============================================================================

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ['payment_number', 'order', 'amount', 'method', 'status', 'gateway', 'created_at']
    list_filter = ['method', 'status', 'gateway', 'created_at']
    search_fields = ['payment_number', 'order__order_number', 'transaction_id', 'reference_id']
    ordering = ['-created_at']
    
    fieldsets = (
        ('Payment Information', {
            'fields': ('payment_number', 'order', 'amount', 'method', 'status')
        }),
        ('Gateway Information', {
            'fields': ('gateway', 'transaction_id', 'reference_id', 'authority')
        }),
        ('Gateway Response', {
            'fields': ('gateway_response',),
            'classes': ('collapse',)
        }),
        ('Fee Information', {
            'fields': ('gateway_fee', 'tax_amount', 'net_amount')
        }),
        ('Refund Information', {
            'fields': ('refund_amount', 'refund_reason'),
            'classes': ('collapse',)
        }),
        ('Time Tracking', {
            'fields': ('paid_at', 'expired_at'),
            'classes': ('collapse',)
        }),
        ('Additional Information', {
            'fields': ('ip_address', 'user_agent'),
            'classes': ('collapse',)
        }),
    )
    
    readonly_fields = ['payment_number']

@admin.register(Refund)
class RefundAdmin(admin.ModelAdmin):
    list_display = ['refund_number', 'payment', 'amount', 'status', 'processed_by', 'created_at']
    list_filter = ['status', 'created_at', 'processed_at']
    search_fields = ['refund_number', 'payment__payment_number', 'reason']
    ordering = ['-created_at']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('payment', 'refund_number', 'amount', 'reason', 'status')
        }),
        ('Processing Information', {
            'fields': ('processed_by', 'refund_reference', 'gateway_response')
        }),
        ('Notes', {
            'fields': ('admin_notes', 'customer_notes'),
            'classes': ('collapse',)
        }),
        ('Time Tracking', {
            'fields': ('processed_at',),
            'classes': ('collapse',)
        }),
    )
    
    readonly_fields = ['refund_number']

# ==============================================================================
# SHIPPING ADMIN
# ==============================================================================

class TrackingEventInline(admin.TabularInline):
    model = TrackingEvent
    extra = 1
    fields = ['status', 'location', 'description', 'timestamp', 'event_code', 'city']

@admin.register(ShippingMethod)
class ShippingMethodAdmin(admin.ModelAdmin):
    list_display = ['name', 'code', 'is_active', 'is_default', 'estimated_days', 'sort_order']
    list_filter = ['is_active', 'is_default']
    search_fields = ['name', 'code', 'description']
    ordering = ['sort_order', 'name']

@admin.register(Shipment)
class ShipmentAdmin(admin.ModelAdmin):
    list_display = ['order', 'tracking_number', 'carrier_name', 'status', 'shipped_at', 'estimated_delivery']
    list_filter = ['status', 'carrier_name', 'shipped_at', 'estimated_delivery']
    search_fields = ['tracking_number', 'order__order_number', 'carrier_name']
    ordering = ['-created_at']
    inlines = [TrackingEventInline]
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('order', 'tracking_number', 'tracking_url', 'shipping_method', 'carrier_name', 'carrier_phone')
        }),
        ('Status', {
            'fields': ('status',)
        }),
        ('Time Tracking', {
            'fields': ('estimated_delivery', 'actual_delivery', 'shipped_at', 'delivered_at')
        }),
        ('Delivery Information', {
            'fields': ('delivery_address', 'delivery_instructions'),
            'classes': ('collapse',)
        }),
        ('Cost', {
            'fields': ('shipping_cost', 'insurance_cost')
        }),
        ('Notes', {
            'fields': ('notes', 'internal_notes'),
            'classes': ('collapse',)
        }),
    )

@admin.register(TrackingEvent)
class TrackingEventAdmin(admin.ModelAdmin):
    list_display = ['shipment', 'status', 'location', 'timestamp']
    list_filter = ['status', 'timestamp']
    search_fields = ['shipment__tracking_number', 'status', 'location', 'description']
    ordering = ['-timestamp']

# ==============================================================================
# WISHLIST ADMIN
# ==============================================================================

class WishlistItemInline(admin.TabularInline):
    model = WishlistItem
    extra = 1
    fields = ['product', 'variant', 'notes', 'priority', 'added_at']
    readonly_fields = ['added_at']

@admin.register(Wishlist)
class WishlistAdmin(admin.ModelAdmin):
    list_display = ['user', 'name', 'is_public', 'item_count', 'created_at']
    list_filter = ['is_public', 'created_at']
    search_fields = ['user__username', 'name', 'description']
    ordering = ['-created_at']
    inlines = [WishlistItemInline]
    
    def item_count(self, obj):
        return obj.items.count()
    item_count.short_description = 'Items'

@admin.register(WishlistItem)
class WishlistItemAdmin(admin.ModelAdmin):
    list_display = ['wishlist', 'product', 'variant', 'priority', 'added_at']
    list_filter = ['priority', 'added_at']
    search_fields = ['wishlist__name', 'wishlist__user__username', 'product__title']
    ordering = ['priority', '-added_at']

# ==============================================================================
# COUPON ADMIN
# ==============================================================================

@admin.register(Coupon)
class CouponAdmin(admin.ModelAdmin):
    list_display = ['code', 'name', 'discount_type', 'discount_value', 'is_active', 'usage_count', 'start_date', 'end_date']
    list_filter = ['discount_type', 'is_active', 'is_public', 'occasion', 'start_date', 'end_date']
    search_fields = ['code', 'name', 'description']
    ordering = ['-created_at']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('code', 'name', 'description', 'discount_type', 'discount_value')
        }),
        ('Buy X Get Y Configuration', {
            'fields': ('buy_quantity', 'get_quantity', 'get_discount_type', 'get_discount_value'),
            'classes': ('collapse',)
        }),
        ('Restrictions', {
            'fields': ('minimum_amount', 'maximum_discount')
        }),
        ('Usage Limits', {
            'fields': ('usage_limit', 'usage_limit_per_user', 'usage_count')
        }),
        ('Product/Category Restrictions', {
            'fields': ('products', 'categories', 'brands', 'sellers', 'exclude_products', 'exclude_categories'),
            'classes': ('collapse',)
        }),
        ('User Restrictions', {
            'fields': ('users', 'user_groups', 'first_time_customers_only'),
            'classes': ('collapse',)
        }),
        ('Time Restrictions', {
            'fields': ('start_date', 'end_date')
        }),
        ('Occasion', {
            'fields': ('occasion', 'custom_occasion_name')
        }),
        ('Status', {
            'fields': ('is_active', 'is_public', 'free_shipping', 'stackable')
        }),
    )
    
    filter_horizontal = ['products', 'categories', 'brands', 'sellers', 'exclude_products', 'exclude_categories', 'users', 'user_groups']

@admin.register(CouponUsage)
class CouponUsageAdmin(admin.ModelAdmin):
    list_display = ['user', 'coupon', 'order', 'discount_amount', 'used_at']
    list_filter = ['used_at']
    search_fields = ['user__username', 'coupon__code', 'order__order_number']
    ordering = ['-used_at']

# ==============================================================================
# REVIEW ADMIN
# ==============================================================================

class ReviewMediaInline(admin.TabularInline):
    model = ReviewMedia
    extra = 1
    fields = ['media_type', 'file', 'thumbnail', 'alt_text']

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['product', 'customer', 'rating', 'status', 'is_verified_purchase', 'created_at']
    list_filter = ['rating', 'status', 'is_verified_purchase', 'is_featured', 'created_at']
    search_fields = ['product__title', 'customer__username', 'title', 'content']
    ordering = ['-created_at']
    inlines = [ReviewMediaInline]
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('product', 'customer', 'seller', 'order', 'rating', 'title', 'content')
        }),
        ('Status', {
            'fields': ('status', 'is_verified_purchase', 'is_featured')
        }),
        ('Seller Response', {
            'fields': ('seller_response', 'seller_response_date'),
            'classes': ('collapse',)
        }),
        ('Community Interaction', {
            'fields': ('helpful_count', 'not_helpful_count')
        }),
        ('Moderation', {
            'fields': ('reported_count', 'moderation_notes'),
            'classes': ('collapse',)
        }),
    )

@admin.register(ReviewMedia)
class ReviewMediaAdmin(admin.ModelAdmin):
    list_display = ['review', 'media_type', 'alt_text', 'created_at']
    list_filter = ['media_type', 'created_at']
    search_fields = ['review__product__title', 'alt_text']
    ordering = ['created_at']

@admin.register(ReviewHelpful)
class ReviewHelpfulAdmin(admin.ModelAdmin):
    list_display = ['review', 'user', 'is_helpful', 'created_at']
    list_filter = ['is_helpful', 'created_at']
    search_fields = ['review__product__title', 'user__username']
    ordering = ['-created_at']

# ==============================================================================
# NOTIFICATION ADMIN
# ==============================================================================

@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ['user', 'type', 'title', 'is_read', 'is_important', 'created_at']
    list_filter = ['type', 'is_read', 'is_important', 'created_at']
    search_fields = ['user__username', 'title', 'message']
    ordering = ['-created_at']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('user', 'type', 'title', 'message')
        }),
        ('Channels', {
            'fields': ('channels',)
        }),
        ('Status', {
            'fields': ('is_read', 'is_archived', 'is_important')
        }),
        ('Delivery Tracking', {
            'fields': ('email_sent', 'sms_sent', 'push_sent', 'email_sent_at', 'sms_sent_at', 'push_sent_at'),
            'classes': ('collapse',)
        }),
        ('Content', {
            'fields': ('action_url', 'action_text', 'icon', 'color')
        }),
        ('Additional Data', {
            'fields': ('data',),
            'classes': ('collapse',)
        }),
        ('Scheduling', {
            'fields': ('send_at',),
            'classes': ('collapse',)
        }),
        ('Time Tracking', {
            'fields': ('read_at',),
            'classes': ('collapse',)
        }),
    )

@admin.register(NotificationTemplate)
class NotificationTemplateAdmin(admin.ModelAdmin):
    list_display = ['name', 'type', 'channel', 'is_active', 'is_default']
    list_filter = ['type', 'channel', 'is_active', 'is_default']
    search_fields = ['name', 'subject_template', 'title_template']
    ordering = ['name']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'type', 'channel', 'is_active', 'is_default')
        }),
        ('Template Content', {
            'fields': ('subject_template', 'title_template', 'message_template')
        }),
        ('Additional Fields', {
            'fields': ('action_url_template', 'action_text_template', 'icon_template')
        }),
    )

# ==============================================================================
# SETTINGS AND UTILITY ADMIN
# ==============================================================================

@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    list_display = ['site_name', 'site_url', 'contact_email', 'currency', 'tax_rate']
    search_fields = ['site_name', 'site_url', 'contact_email', 'company_name']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('site_name', 'site_url', 'site_description', 'site_keywords')
        }),
        ('Visual Assets', {
            'fields': ('logo', 'favicon', 'banner')
        }),
        ('Contact Information', {
            'fields': ('contact_email', 'support_email', 'phone', 'mobile', 'fax', 'address')
        }),
        ('Social Media', {
            'fields': ('social_facebook', 'social_twitter', 'social_instagram', 'social_linkedin', 'social_telegram', 'social_whatsapp', 'social_youtube')
        }),
        ('Business Information', {
            'fields': ('company_name', 'company_registration', 'economic_code', 'national_id')
        }),
        ('Store Settings', {
            'fields': ('currency', 'currency_symbol', 'tax_rate', 'tax_included')
        }),
        ('Shipping Settings', {
            'fields': ('default_shipping_cost', 'free_shipping_threshold')
        }),
        ('Order Settings', {
            'fields': ('min_order_amount', 'max_order_amount')
        }),
        ('User Settings', {
            'fields': ('allow_registration', 'require_email_verification', 'require_phone_verification', 'allow_guest_checkout')
        }),
        ('Review Settings', {
            'fields': ('allow_reviews', 'require_purchase_to_review', 'auto_approve_reviews')
        }),
        ('Security Settings', {
            'fields': ('maintenance_mode', 'maintenance_message', 'enable_captcha')
        }),
        ('Notification Settings', {
            'fields': ('email_notifications', 'sms_notifications', 'push_notifications')
        }),
        ('Inventory Settings', {
            'fields': ('default_warehouse', 'enable_low_stock_alerts', 'low_stock_threshold_percentage', 
                      'enable_expiry_alerts', 'expiry_alert_days', 'auto_reorder_enabled', 'auto_reorder_percentage')
        }),
        ('SEO Settings', {
            'fields': ('google_analytics_id', 'google_tag_manager_id', 'facebook_pixel_id'),
            'classes': ('collapse',)
        }),
        ('API Settings', {
            'fields': ('google_maps_api_key',),
            'classes': ('collapse',)
        }),
    )

@admin.register(ActivityLog)
class ActivityLogAdmin(admin.ModelAdmin):
    list_display = ['user', 'action', 'description', 'ip_address', 'created_at']
    list_filter = ['action', 'created_at']
    search_fields = ['user__username', 'action', 'description', 'request_path']
    ordering = ['-created_at']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('user', 'action', 'description')
        }),
        ('Request Information', {
            'fields': ('ip_address', 'user_agent', 'request_method', 'request_path'),
            'classes': ('collapse',)
        }),
        ('Additional Information', {
            'fields': ('object_type', 'object_id', 'object_repr')
        }),
        ('Additional Data', {
            'fields': ('extra_data',),
            'classes': ('collapse',)
        }),
    )

@admin.register(Banner)
class BannerAdmin(admin.ModelAdmin):
    list_display = ['title', 'banner_type', 'position', 'is_active', 'start_date', 'end_date', 'sort_order']
    list_filter = ['banner_type', 'is_active', 'position']
    search_fields = ['title', 'subtitle', 'link_url']
    ordering = ['sort_order', '-created_at']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'subtitle', 'banner_type', 'position', 'is_active', 'sort_order')
        }),
        ('Media', {
            'fields': ('image', 'mobile_image')
        }),
        ('Link', {
            'fields': ('link_url', 'link_target')
        }),
        ('Schedule', {
            'fields': ('start_date', 'end_date')
        }),
    )

@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ['customer_name', 'company', 'rating', 'is_active', 'is_featured', 'sort_order']
    list_filter = ['rating', 'is_active', 'is_featured']
    search_fields = ['customer_name', 'customer_email', 'company', 'content']
    ordering = ['sort_order', '-created_at']

@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = ['question', 'category', 'is_active', 'is_featured', 'sort_order']
    list_filter = ['category', 'is_active', 'is_featured']
    search_fields = ['question', 'answer']
    ordering = ['category', 'sort_order', 'question']
    prepopulated_fields = {'slug': ('question',)}
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('question', 'answer', 'category', 'slug')
        }),
        ('Status', {
            'fields': ('is_active', 'is_featured', 'sort_order')
        }),
    )

# ==============================================================================
# CUSTOM ADMIN SITE CONFIGURATION
# ==============================================================================

admin.site.site_header = 'E-Commerce Management System'
admin.site.site_title = 'E-Commerce Admin'
admin.site.index_title = 'Welcome to E-Commerce Administration'

# Customize admin site for better performance
admin.site.enable_nav_sidebar = True