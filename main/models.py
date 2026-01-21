from django.db import models

# Create your models here.
class Products(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='product_images/', null=True, blank=True)
    image2 = models.ImageField(upload_to='product_images/', null=True, blank=True)
    image3 = models.ImageField(upload_to='product_images/', null=True, blank=True)
    price1 = models.IntegerField()
    price2 = models.IntegerField()
    # name = models.Charfield(max_length=50)
    # image = models.ImageField(upload_to='images/')

class Products_cat(models.Model):
    name_cat = models.CharField(max_length=30, null=True, blank=True)
    image_cat = models.ImageField(upload_to='product_cat/', null =True, blank=True)

