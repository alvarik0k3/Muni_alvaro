from django.db import models
from registrar.models import Perfil

class Direccion(models.Model):
    user = models.OneToOneField(Perfil,blank=True,null=True,on_delete=models.CASCADE)
    nombre = models.CharField(max_length=120) 
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f'{self.nombre}'

