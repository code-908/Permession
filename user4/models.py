from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class Post(models.Model):
    telefon_nomer = models.CharField(max_length=20)
    surname = models.CharField(max_length=200)
    age = models.IntegerField()

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    class Meta:
        db_table='Post'