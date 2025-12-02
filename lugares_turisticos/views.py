from django.shortcuts import render

def roatan(request):
    return render(request, 'turismo/roatan.html') 
    
def pbonito(request):
    return render(request, 'turismo/pbonito.html')

def copan(request):
    return render(request, 'turismo/copan.html')

def yojoa(request):
    return render(request, 'turismo/yojoa.html')

def utila(request):
    return render(request, 'turismo/utila.html')

def ccochinos(request):
    return render(request, 'turismo/ccochinos.html')   

def ceiba(request):
    return render(request, 'turismo/ceiba.html')

def tela(request):
    return render(request, 'turismo/tela.html')


