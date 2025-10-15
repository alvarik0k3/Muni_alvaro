from django.contrib.auth.forms import UserCreationForm
from .models import Perfil
from django import forms
from django.contrib.auth.models import User
class CrearPerfil(UserCreationForm):
    class Meta:
        model = User
        fields=['username','email','password1','password2']

class PerfilForm(forms.ModelForm):
    class Meta:
        model = Perfil
        fields =['name','last_name','phone']

