from django.contrib import admin

from .models import (
    Product,
    Delivery,
    Category
)


# =====================================================
# PRODUCT ADMIN
# =====================================================

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'name',
        'price',
        'category',
        'user'
    )

    list_editable = (
        'price',
    )

    readonly_fields = (
        'id',
    )

    search_fields = (
        'name',
        'description'
    )

    list_filter = (
        'category',
        'created_at'
    )


# =====================================================
# DELIVERY ADMIN
# =====================================================

@admin.register(Delivery)
class DeliveryAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'customer_name',
        'phone',
        'product'
    )

    list_editable = (
        'phone',
    )

    readonly_fields = (
        'id',
    )

    search_fields = (
        'customer_name',
        'phone'
    )

    list_filter = (
        'created_at',
    )


# =====================================================
# CATEGORY ADMIN
# =====================================================

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'name'
    )

    search_fields = (
        'name',
    )