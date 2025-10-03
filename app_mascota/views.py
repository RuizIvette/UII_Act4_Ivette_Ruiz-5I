from django.shortcuts import render

# Create your views here.
def index(request):
    mascotas = [
        {"nombre": "Firulais", "especie": "Perro", "edad": 3},
        {"nombre": "Michi", "especie": "Gato", "edad": 2},
        {"nombre": "Burbuja", "especie": "Pez", "edad": 1},
    ]
    return render(request, "index.html",{"mascotas": mascotas})