from django.contrib import admin
from .models import Boss
# Register your models here.

class BossAdmin(admin.ModelAdmin):
    list_display = ('id','surname','age','gender')

admin.site.register(Boss,BossAdmin)    