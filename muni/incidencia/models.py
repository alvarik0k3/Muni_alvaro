from django.db import models
from departamento.models import Departamento
from territorial.models import Territorial
from cuadrilla.models import Cuadrilla

# Create your models here.
class Incidencia(models.Model):
    departamento = models.ForeignKey(Departamento, on_delete=models.CASCADE, blank = True,null=True)
    territorial = models.ForeignKey(Territorial, on_delete=models.CASCADE, blank = True,null=True)
    cuadrilla = models.ForeignKey(Cuadrilla, on_delete=models.CASCADE, blank = True,null=True)
    class Estados(models.TextChoices):
        ABIERTA = 'ABIERTA', 'Abierta'
        DERIVADA = 'DERIVADA', 'Derivada'
        EN_PROCESO = 'EN_PROCESO', 'En Proceso'
        RECHAZADA = 'RECHAZADA', 'Rechazada'
        PENDIENTE_VALIDACION = 'PEND_VALIDACION', 'Pendiente de Validación'
        FINALIZADA = 'FINALIZADA', 'Finalizada'
    estado = models.CharField(
        max_length =120,
        choices = Estados.choices,
        default = Estados.ABIERTA
    )
    timestamp = models.DateField(auto_now_add = True)
    nombre = models.CharField(max_length = 120)
    is_active = models.BooleanField(default=True)

class IncidenciaMultimedia(models.Model):
    incidencia = models.ForeignKey(Incidencia, on_delete=models.CASCADE,blank=True,null=True)
    imagen= models.ImageField(upload_to='territorial/')
    video = models.FileField(upload_to='territorial/')
    timestamp = models.DateField(auto_now_add='True')

class Pregunta(models.Model):
    pregunta= models.TextField()

class PreguntaIncidencia(models.Model):
    incidecia = models.ForeignKey(Incidencia, on_delete=models.CASCADE,blank=True,null=True)
    pregunta = models.ForeignKey(Pregunta, on_delete=models.CASCADE,blank=True,null=True)




class Encuesta(models.Model):
    incidencia = models.ForeignKey(Incidencia, on_delete=models.CASCADE, blank=True,null=True)
    descripcion = models.TextField()
    ubicacion = models.CharField(max_length=300)
    class Prioridad(models.TextChoices):
        ALTA = 'ALTA','alta'
        MEDIA = 'MEDIA','media'
        BAJA = 'BAJA','baja'
        SIN= 'SIN','sin prioridad'
    prioridad = models.CharField(
        max_length = 120,
        choices = Prioridad.choices,
        default = Prioridad.SIN
    )

class Vecino(models.Model):
    encuesta = models.ForeignKey(Encuesta, on_delete= models.CASCADE, blank=True , null=True)
    nombre = models.CharField(max_length=120)

class Respuesta(models.Model):
    vecino = models.ForeignKey(Vecino,on_delete= models.CASCADE, blank=True , null=True)
    respuesta = models.TextField()
    pregunta_incidencia = models.ForeignKey(PreguntaIncidencia,on_delete= models.CASCADE, blank=True , null=True)

class ResolucionIncidencia(models.Model):
    incidencia = models.OneToOneField(Incidencia, on_delete=models.CASCADE, blank=True,null=True)
    cuadrilla = models.ForeignKey(Cuadrilla, on_delete=models.CASCADE, blank = True,null=True)
    imagen= models.ImageField(upload_to='cuadrilla/')
    timestamp = models.DateField(auto_now_add='True')
    descripcion = models.TextField()
    

