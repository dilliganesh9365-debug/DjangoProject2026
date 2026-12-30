from django.db import models

class products(models.Model):
    product_name = models.CharField(max_length=100)
    product_price = models.IntegerField()
    category = models.CharField(max_length=100)

    def __str__(self):
        return self.product_name


