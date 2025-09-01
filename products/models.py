from django.db import models


class Product(models.Model):
    product_name = models.CharField(max_length=120)
    price = models.IntegerField()
    product_image = models.ImageField(upload_to="products/")
    stock = models.IntegerField()
