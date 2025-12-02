from django.urls import path
from . import views

app_name = 'edificios'

urlpatterns = [
    path('pnacional/', views.pnacional, name='pnacional'),
    path('catedralt/', views.catedralt, name='catedralt'),
    path('tnacional/', views.tnacional, name='tnacional'),
    path('suyapa/', views.suyapa, name='suyapa'),
    path('santbarbara/', views.santbarbara, name='santbarbara'),
    path('casapresidencial/', views.casapresidencial, name='casapresidencial'),
    path('merced/', views.merced, name='merced'),
    path('pmunicipal/', views.pmunicipal, name='pmunicipal'),
]