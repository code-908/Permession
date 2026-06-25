from django.contrib import admin
from .models import Post
# Register your models here.

class PostAdmin(admin.ModelAdmin):
    list_display = ('id', 'telefon_nomer','surname','age')

admin.site.register(Post,PostAdmin)    