from django.contrib import admin
from .models import ChocolateProduct, Category
# Register your models here.

class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name',]


class ChocolateProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'price', 'quantity', 'chocolate_type']
    list_filter = ['chocolate_type', 'categories']
    search_fields = ['name',]

admin.site.register(Category, CategoryAdmin)
admin.site.register(ChocolateProduct, ChocolateProductAdmin)