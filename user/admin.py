from django.contrib import admin
from .models import Orders
# Register your models here.

class OrdersAdmin(admin.ModelAdmin):
    list_display = ('id','name','bio','price',)

admin.site.register(Orders,OrdersAdmin)    
