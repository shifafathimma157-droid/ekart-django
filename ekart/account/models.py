from django.db import models

# Create your models here.

class Product(models.Model):
    title=models.CharField(max_length=100)
    description=models.CharField(max_length=100)
    price=models.IntegerField()
    photo=models.ImageField(upload_to="product_images")
    options=(
        ("Mobile Phone","Mobile Phone"),
        ("Tablet","Tablet"),
        ("Laptop","Laptop"),
    )
    category=models.CharField(max_length=100,choices=options)