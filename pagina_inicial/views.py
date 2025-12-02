from django.shortcuts import render

def index(request):
    return render(request, 'pagina_inicial/index.html')  # Ruta correcta

def planificar_viaje(request):
    return render(request, 'pagina_inicial/planificar_viaje.html')  

def diseñadores(request):
    return render(request, 'pagina_inicial/diseñadores.html')

