from django.contrib import admin
from .models import ProductReview
# Register your models here.

class ProductReviewAdmin(admin.ModelAdmin):
    list_display = ['user', 'product', 'rating', 'created_at']
    list_filter = ['rating',]

admin.site.register(ProductReview, ProductReviewAdmin)