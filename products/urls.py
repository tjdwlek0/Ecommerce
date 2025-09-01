from django.urls import path
from . import views

app_name = "products"

urlpatterns = [
    path("/", view=views.product_list_view, name="product_list"),
    path("<int:pk>/", view=views.product_detail_view, name="product_detail"),
]
