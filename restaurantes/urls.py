from django.urls import path
from . import views

app_name = 'restaurantes'  # Namespace correctamente definido aquí

urlpatterns = [
    path('restauranteshn', views.restauranteshn, name='restauranteshn'),

    
]