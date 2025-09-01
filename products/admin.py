from django.contrib import admin

from products.models import Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = [
        "product_name",
        "price",
        "product_image",
        "stock",
    ]
    search_fields = ["product_name"]
