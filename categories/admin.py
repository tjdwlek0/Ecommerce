from django.contrib import admin

from categories.models import Category


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ["category_name", "slug"]
    search_fields = ["category_name"]

    prepopulated_fields = {"slug": ("category_name",)}
