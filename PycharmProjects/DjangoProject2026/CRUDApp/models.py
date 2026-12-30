from django.db import models

class Employee(models.Model):
    empID = models.IntegerField(unique=True)
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    email = models.EmailField()
    address = models.CharField(max_length=500)

    def __str__(self):
        return self.name
