from django.db import models
from django.contrib.auth.models import User
# Create your models here.

JOB = (
    ('mugalim', 'Mugalim'),
    ('programist', 'Programist')
)
class Product(models.Model):
    surname = models.CharField(max_length=300)
    job = models.CharField(max_length=300, choices=JOB)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    def __str__(self):
        return self.surname
    
    class Meta:
        db_table='Product'