from django.db import models
from direccion.models import Direccion
from registrar.models import Perfil
# Create your models here.

class Departamento(models.Model):
    user = models.OneToOneField(Perfil, blank=True,null=True,on_delete=models.CASCADE)
    direccion =models.ForeignKey(Direccion,blank=True,null=True,on_delete=models.CASCADE)
    nombre = models.CharField(max_length=120)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f'{self.nombre}, de la direccion: {self.direccion}'