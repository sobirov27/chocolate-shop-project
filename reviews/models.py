from django.db import models
from users.models import User
from products.models import ChocolateProduct

# Create your models here.

class ProductReview(models.Model):
    RATING_CHOICES = [
        (1, '1'),
        (2, '2'),
        (3, '3'),
        (4, '4'),
        (5, '5'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(ChocolateProduct,on_delete=models.CASCADE,related_name='reviews')
    rating = models.IntegerField(choices=RATING_CHOICES)
    description = models.TextField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.product.name} | {self.rating}"
