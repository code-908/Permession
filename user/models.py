from django.db import models
from django.contrib.auth.models import User
# Create your models here.

class Orders(models.Model):
    name = models.CharField(max_length=100)
    bio = models.TextField(max_length=400)
    price = models.PositiveIntegerField()
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    def __str__(self) -> str:
        return self.name

    class Meta:
        db_table='Orders'    