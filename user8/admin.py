from django.contrib import admin
from .models import Course

# Register your models here.

class CourseAdmin(admin.ModelAdmin):
    list_display = ('id','bio','title','username')

admin.site.register(Course,CourseAdmin)
