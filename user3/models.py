from django.db import models
from django.contrib.auth.models import User
# Create your models here.

PHONE = (
    ('infinix,', 'Infinix'),
    ('samsung', 'Samsung'),
    ('redmi', 'Redmi'),
    ('iphone', 'iphone'),
)

class Phone(models.Model):
    name = models.CharField(max_length=200)
    phone = models.CharField(max_length=100, choices=PHONE)
    email = models.EmailField(max_length=500)
    user = models.ForeignKey(User,on_delete=models.CASCADE)