from django.contrib import admin
from django.urls import path
from . import views

app_name = 'direccion'
urlpatterns = [
    path('', views.DireccionListView.as_view(), name='direccion'),
    path('crear/', views.DireccionCreateView.as_view(), name='crear'),
    path('borrar/<int:id>', views.borrar_view, name='borrar'),
    path('editar/<int:pk>', views.DireccionUpdateView.as_view(),name='editar')


]
