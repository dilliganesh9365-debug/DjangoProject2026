from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.IntegerField()
    category = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Employee(models.Model):
    emp_name = models.CharField(max_length=100)
    emp_id = models.IntegerField()
    emp_role = models.CharField(max_length=50)

    def __str__(self):
        return self.emp_name

