from django.contrib import admin

from products.models import Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = [
        "product_name",
        "product_image",
        "price",
        "stock",
        "is_available",
        "created_at",
        "updated_at",
        "category",
    ]
    search_fields = ["product_name"]
    # list_filter = ["is_available", "category__category_name"]
