from django.db import models
from django.contrib.auth.models import User, Group


# Create your models here.

class Perfil(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE)
    grupo =models.ForeignKey(Group, on_delete=models.SET_DEFAULT, default=1)
    name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    phone = models.CharField(max_length=50)

    def __str__(self):
        return f'{self.name} {self.last_name} rol: {self.grupo.name}'
