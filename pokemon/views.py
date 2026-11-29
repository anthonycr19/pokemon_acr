from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def inicio(request):
    return HttpResponse("Bienvenido a Pókemon Trainer Manager")


def detalle(request, pk):
    return HttpResponse(f"Captura solicitada: {pk}")

def pokemon(request):
    data_mensaje = {
        "titulo": "Bienvenido al app de Pokemon Trainer Manager",
    }

    return render(request, "pokemon/bienvenida.html", data_mensaje)

def pokemon_list(request):
    #data_context = {
    #    'nombre': 'Charmander',
    #    'numero_pokedex': '5'
    #}

    data_context = [
        {
            'nombre': 'Charmander',
            'numero_pokedex': '5',
            'region': 'Kanto',
            'nivel': 4,
        },
        {
            'nombre': 'Ditto',
            'numero_pokedex': '15',
            'region': 'Kanto',
            'nivel': 40,
        },
        {
            'nombre': 'Pikachu',
            'numero_pokedex': '25',
            'region': 'Kanto',
            'nivel': 24,
        },
        {
            'nombre': 'Geodude',
            'numero_pokedex': '35',
            'region': 'Kanto',
            'nivel': 16,
        },
    ]

    return render(request, 'pokemon/home_2.html', context={'data': data_context})
