from django.db import models
from django.contrib.auth.models import User
# Create your models here.

GENDER = (
   ('erker', 'Erkek'),
   ('ayel', 'Ayel') 
)

class Boss(models.Model):
    surname = models.CharField(max_length=300)
    age = models.IntegerField()
    gender = models.CharField(max_length=20, choices=GENDER)
    user = models.ForeignKey(User,on_delete=models.CASCADE)

   
    
    class Meta:
        db_table='Boss'