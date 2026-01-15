from django.db import models
from django.core.validators import MinValueValidator

# Create your models here.

class Category(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class ChocolateProduct(models.Model):
    class ChocolateType(models.TextChoices):
        DARK = 'dark', 'Dark'
        MILK = 'milk', 'Milk'
        WHITE = 'white', 'White'

    name = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=10,decimal_places=2)
    quantity = models.PositiveIntegerField()
    chocolate_type = models.CharField(max_length=20,choices=ChocolateType.choices)
    categories = models.ManyToManyField(Category, related_name='products')

    def __str__(self):
        return self.name
