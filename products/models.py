from django.db import models


class Product(models.Model):
    name = models.CharField(max_length=120)
    price = models.IntegerField()
    image = models.ImageField(upload_to="products/")
    stock = models.IntegerField()
