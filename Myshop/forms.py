from django import forms

from .models import (
    Product,
    Delivery
)


# =====================================================
# PRODUCT FORM
# =====================================================

class ProductForm(forms.ModelForm):

    class Meta:

        model = Product

        fields = [
            'name',
            'price',
            'description',
            'category',
            'image'
        ]


# =====================================================
# DELIVERY FORM
# =====================================================

class DeliveryForm(forms.ModelForm):

    class Meta:

        model = Delivery

        fields = [
            'customer_name',
            'address',
            'phone'
        ]