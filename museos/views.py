from django.shortcuts import render

def mariposa(request):
    return render(request, 'museos/mariposa.html')

def mid(request):
    return render(request, 'museos/mid.html')

def antropologia(request):
    return render(request, 'museos/antropologia.html')

def militar(request):
    return render(request, 'museos/militar.html')

def mcopan(request):
    return render(request, 'museos/mcopan.html')

def mgarifuna(request):
    return render(request, 'museos/mgarifuna.html')

def arte(request):
    return render(request, 'museos/arte.html')

def hnatural(request):
    return render(request, 'museos/hnatural.html')







