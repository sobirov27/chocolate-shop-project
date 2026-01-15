from django.contrib import admin
from .models import Order
# Register your models here.

class OrderAdmin(admin.ModelAdmin):
    list_display = ['user', 'status', 'total_price', 'order_date']
    list_filter = ['status',]

admin.site.register(Order, OrderAdmin)