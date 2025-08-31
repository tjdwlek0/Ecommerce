from django.shortcuts import render

from products.models import Product


def product_list_view(request):
    products = Product.objects.all()
    context = {"products": products}
    return render(request, template_name="products/products_list.html", context=context)
