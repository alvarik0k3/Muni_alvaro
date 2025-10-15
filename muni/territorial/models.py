from django.db import models
from registrar.models import Perfil
# Create your models here.

class Territorial(models.Model):
    user = models.OneToOneField(Perfil, on_delete= models.CASCADE, blank=True,null=True)
    is_active = models.BooleanField(default= True)
