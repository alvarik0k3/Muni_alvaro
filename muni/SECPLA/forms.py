from registrar.models import Perfil
from django import forms
from django.contrib.auth.models import User,Group
class EditarForm(forms.ModelForm):
    class Meta:
        model = Perfil
        fields = ['name','last_name','phone']

class EmailForm(forms.ModelForm):
    class Meta:
        model = User
        fields= ['email']

class GroupForm(forms.ModelForm):
    class Meta:
        model = Group
        fields=['name']

