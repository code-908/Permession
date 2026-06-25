from django.db import models
from django.contrib.auth.models import User
# Create your models here.

HP = (
    ('hp', 'Hp'),
    ('aser', 'Aser'),
    ('asus', 'Asus'),
    ('mackbook', 'Mackbook'),
    ('honor', 'Honor')
)

class Worker(models.Model):
    name = models.CharField(max_length=300)
    notebook = models.CharField(max_length=200,choices=HP)
    user = models.ForeignKey(User,on_delete=models.CASCADE)

    class Meta:
        db_table='Worker'
    