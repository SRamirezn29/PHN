from django.urls import path
from . import views

app_name = 'historia_curiosidades'  # Namespace correctamente definido aquí


urlpatterns = [
    path('historias/', views.historias, name='historias'),
]