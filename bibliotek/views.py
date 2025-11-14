from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request, 'bibliotek/index.html')

def forfattere(request):
    return render(request, 'bibliotek/forfattere.html')