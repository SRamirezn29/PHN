from django.shortcuts import render

# Create your views here.
def historias (request):
    return render(request, 'historias/historias.html')

