from django.db import models
from django.contrib.auth.models import User
# Create your models here.


RAYON = (
    ('samanbay', 'Samanbay'),
    ('oraqbalga', 'Oraqbalga'),
    ('xalxoz', 'Xalxoz'),
)
class Teacher(models.Model):
    jasaw_orin = models.CharField(max_length=100,choices=RAYON)
    telefon_nomer = models.CharField(max_length=20)
    user = models.ForeignKey(User,on_delete=models.CASCADE)

    class Meta:
        db_table='Teacher'