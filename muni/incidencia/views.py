from django.shortcuts import render, redirect
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, CreateView, UpdateView
from .models import Incidencia, Encuesta, IncidenciaMultimedia, ResolucionIncidencia
from .forms import EncuestaForm, IncidenciaMultimediaForm, ResolucionIncidenciaForm

# Create your views here.

class IncidenciaListView(LoginRequiredMixin, ListView):
    model = Incidencia
    context_object_name = 'incidencias'
    template_name = 'incidencia/list.html'
    login_url = '/home/login/'

def detalle_view(request, pk):
    obj = Incidencia.objects.get(pk=pk)
    encuesta = None
    multimedia = None
    resolucion = None
    
    try:
        encuesta = Encuesta.objects.get(incidencia=obj)
    except:
        pass
    
    try:
        multimedia = IncidenciaMultimedia.objects.filter(incidencia=obj)
    except:
        pass
        
    try:
        resolucion = ResolucionIncidencia.objects.get(incidencia=obj)
    except:
        pass
    
    context = {
        'obj': obj,
        'encuesta': encuesta,
        'multimedia': multimedia,
        'resolucion': resolucion,
    }
    return render(request, 'incidencia/detalle.html', context)

class IncidenciaUpdateView(LoginRequiredMixin, UpdateView):
    model = Incidencia
    fields = ['nombre', 'departamento', 'territorial', 'cuadrilla', 'estado']
    template_name = 'incidencia/update.html'
    login_url = '/home/login/'
    success_url = '/incidencia/'
    
    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        form.fields['departamento'].queryset = form.fields['departamento'].queryset.filter(is_active=True)
        form.fields['territorial'].queryset = form.fields['territorial'].queryset.filter(is_active=True)
        form.fields['cuadrilla'].queryset = form.fields['cuadrilla'].queryset.filter(is_active=True)
        return form

class IncidenciaCreateView(LoginRequiredMixin, CreateView):
    model = Incidencia
    fields = ['nombre', 'departamento', 'territorial', 'cuadrilla', 'estado']
    template_name = 'incidencia/crear.html'
    login_url = '/home/login/'
    success_url = '/incidencia/'
    
    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        form.fields['departamento'].queryset = form.fields['departamento'].queryset.filter(is_active=True)
        form.fields['territorial'].queryset = form.fields['territorial'].queryset.filter(is_active=True)
        form.fields['cuadrilla'].queryset = form.fields['cuadrilla'].queryset.filter(is_active=True)
        return form

def crear_encuesta_view(request, pk):
    incidencia = Incidencia.objects.get(pk=pk)
    
    if request.method == 'POST':
        form = EncuestaForm(request.POST)
        if form.is_valid():
            encuesta = form.save(commit=False)
            encuesta.incidencia = incidencia
            encuesta.save()
            return redirect('incidencia:detalle', pk=pk)
    else:
        form = EncuestaForm()
    
    context = {
        'form': form,
        'incidencia': incidencia,
    }
    return render(request, 'incidencia/crear_encuesta.html', context)

def agregar_multimedia_view(request, pk):
    incidencia = Incidencia.objects.get(pk=pk)
    
    if request.method == 'POST':
        form = IncidenciaMultimediaForm(request.POST, request.FILES)
        if form.is_valid():
            multimedia = form.save(commit=False)
            multimedia.incidencia = incidencia
            multimedia.save()
            return redirect('incidencia:detalle', pk=pk)
    else:
        form = IncidenciaMultimediaForm()
    
    context = {
        'form': form,
        'incidencia': incidencia,
    }
    return render(request, 'incidencia/agregar_multimedia.html', context)

def crear_resolucion_view(request, pk):
    incidencia = Incidencia.objects.get(pk=pk)
    
    if request.method == 'POST':
        form = ResolucionIncidenciaForm(request.POST, request.FILES)
        if form.is_valid():
            resolucion = form.save(commit=False)
            resolucion.incidencia = incidencia
            resolucion.save()
            return redirect('incidencia:detalle', pk=pk)
    else:
        form = ResolucionIncidenciaForm()
    
    context = {
        'form': form,
        'incidencia': incidencia,
    }
    return render(request, 'incidencia/crear_resolucion.html', context)

def borrar_view(request, pk):
    obj = Incidencia.objects.get(pk=pk)
    context = {
        'obj': obj
    }
    if request.method == 'POST':
        obj.is_active = False
        obj.departamento = None
        obj.territorial = None
        obj.cuadrilla = None
        obj.save()
        return redirect('/incidencia/')
    return render(request, 'incidencia/borrar.html', context)