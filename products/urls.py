from django.urls import path
from . import views

app_name = "products"

urlpatterns = [
    path("", view=views.product_list_view, name="product_list"),
]
