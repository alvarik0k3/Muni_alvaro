
from django.urls import path
from . import views


app_name = 'incidencia'
urlpatterns = [
    path('', views.IncidenciaListView.as_view(), name='incidencia'),
    path('detalle/<int:pk>', views.detalle_view, name='detalle'),
    path('update/<int:pk>', views.IncidenciaUpdateView.as_view(), name='update'),
    path('crear/', views.IncidenciaCreateView.as_view(), name='crear'),
    path('borrar/<int:pk>', views.borrar_view, name='borrar'),
    path('crear-encuesta/<int:pk>', views.crear_encuesta_view, name='crear_encuesta'),
    path('agregar-multimedia/<int:pk>', views.agregar_multimedia_view, name='agregar_multimedia'),
    path('crear-resolucion/<int:pk>', views.crear_resolucion_view, name='crear_resolucion'),
]
