from django.urls import path
from . import views


app_name = 'SECPLA'
urlpatterns=[
    path('', views.secpla_view, name='secpla'),
    path('gestion_usuario/', views.gestion_usurario_view, name='gestion'),
    path('borrar/', views.borrar_view, name='borrar'),
    path('editar/<int:id>', views.editar_view, name='editar'),
    path('crear/', views.crear_view, name='crear'),
    path('roles/',views.roles_view, name='roles')

]
