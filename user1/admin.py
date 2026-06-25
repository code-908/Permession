from django.contrib import admin
from .models import Product
# Register your models here.

class ProductAdmin(admin.ModelAdmin):
    list_display = ('id','surname','job')

admin.site.register(Product,ProductAdmin)
