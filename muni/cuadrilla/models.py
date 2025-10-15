from django.db import models
from registrar.models import Perfil
from departamento.models import Departamento
# Create your models here.

class Cuadrilla(models.Model):
    user  =  models.OneToOneField(Perfil, blank= True , null=True, on_delete=models.CASCADE)
    departamento = models.ForeignKey(Departamento,blank=True , null=True, on_delete=models.CASCADE)
    nombre = models.CharField(max_length=120)
    is_active = models.BooleanField(default=True)


