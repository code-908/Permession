from django.db import models
from django.contrib.auth.models import User
# Create your models here.

QALA = (
    ('kegeyli', 'Kegeyli'),
    ('xalxabat', 'Xalxabat'),
    ('nokis', 'Nokis')
)
class Book(models.Model):
    age = models.IntegerField()
    qala = models.CharField(max_length=100, choices=QALA)
    user = models.ForeignKey(User,on_delete=models.CASCADE)

    class Meta:
        db_table='Book'