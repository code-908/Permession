from django.contrib import admin
from .models import Teacher
# Register your models here.

class TeacherAdmin(admin.ModelAdmin):
    list_display = ('id','jasaw_orin','telefon_nomer')

admin.site.register(Teacher,TeacherAdmin)    