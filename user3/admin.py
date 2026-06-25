from django.contrib import admin
from .models import Phone
# Register your models here.

class PhoneAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'phone', 'email')

admin.site.register(Phone,PhoneAdmin)    