from django.db import models

# Create your models here.
class Laptop(models.Model):
    brand = models.CharField(max_length=20)
    title = models.CharField(max_length=20)
    cpu = models.CharField(max_length=30)
    memory = models.CharField(max_length=30)
    gpu = models.CharField(max_length=30)
    storage = models.CharField(max_length=30)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.title