from django import forms

from .models import (
    Incidencia,
    IncidenciaMultimedia,
    Encuesta,
    Vecino,
    Pregunta,
    Respuesta,
    ResolucionIncidencia
)

class IncidenciaForm(forms.ModelForm):

    class Meta:
        model = Incidencia
        fields = ['nombre']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: Bache en la calle'}),
        }

class EncuestaForm(forms.ModelForm):

    class Meta:
        model = Encuesta
        fields = ['descripcion', 'ubicacion', 'prioridad']
        widgets = {
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Describa el problema detalladamente...'}),
            'ubicacion': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: Av. Concha y Toro, frente al #123'}),
            'prioridad': forms.Select(attrs={'class': 'form-select'}),
        }

class IncidenciaMultimediaForm(forms.ModelForm):

    class Meta:
        model = IncidenciaMultimedia
        fields = ['imagen', 'video']
        widgets = {
            'imagen': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            'video': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }

class ResolucionIncidenciaForm(forms.ModelForm):

    class Meta:
        model = ResolucionIncidencia
        fields = ['descripcion', 'imagen']
        labels = {
            'descripcion': 'Descripción de la solución',
            'imagen': 'Imagen de evidencia (trabajo realizado)'
        }
        widgets = {
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Se realizó el bacheo del área afectada...'}),
            'imagen': forms.ClearableFileInput(attrs={'class': 'form-control'}),
        }

class VecinoForm(forms.ModelForm):

    class Meta:
        model = Vecino
        fields = ['nombre']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre del vecino'}),
        }


class PreguntaForm(forms.ModelForm):

    class Meta:
        model = Pregunta
        fields = ['pregunta']
        widgets = {
            'pregunta': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }

class RespuestaForm(forms.ModelForm):

    class Meta:
        model = Respuesta
        fields = ['respuesta']
        widgets = {
            'respuesta': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }