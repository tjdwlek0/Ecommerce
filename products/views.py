from django.shortcuts import render

from products.models import Product


def product_list_view(request):
    products = Product.objects.all()
    context = {"products": products}
    return render(request, template_name="products/products_list.html", context=context)


def product_detail_view(request, pk):
    product = Product.objects.get(pk=pk)
    context = {"product": product}
    return render(
        request, template_name="products/product_detail.html", context=context
    )
