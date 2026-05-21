from django.db import models

from django.contrib.auth.models import User


# =====================================================
# CATEGORY
# =====================================================

class Category(models.Model):

    name = models.CharField(max_length=100)

    def __str__(self):

        return self.name


# =====================================================
# PRODUCT
# =====================================================

class Product(models.Model):

    name = models.CharField(max_length=100)

    price = models.FloatField()

    description = models.TextField()

    image = models.ImageField(
        upload_to='products/',
        null=True,
        blank=True
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        null=True
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        null=True
    )

    def __str__(self):

        return self.name


# =====================================================
# CART / ORDER
# =====================================================

class Delivery(models.Model):

    customer_name = models.CharField(max_length=100)

    address = models.TextField()

    phone = models.CharField(max_length=20)

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):

        return self.customer_name