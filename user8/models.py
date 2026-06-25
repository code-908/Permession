from django.db import models
from django.contrib.auth.models import User
# Create your models here.


class Course(models.Model):
    bio = models.TextField(max_length=300)
    title = models.CharField(max_length=300)
    username = models.CharField(max_length=400)
    user = models.ForeignKey(User,on_delete=models.CASCADE)

    def __str__(self):
        return self.username
    
    class Meta:
        db_table='Course'
