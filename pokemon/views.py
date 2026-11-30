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

"""
Participación:

Realizar en el archivo home_2.html las siguiente tablas:

1. Crear una segunda tabla donde se muestren únicamente los Pokémon pertenecientes a la región Kanto 
y cuyo nivel sea mayor o igual a 30.

Para ello combinar las estructuras de iteración, las estructuras condicionales, los operadores de comparación 
y un operador lógico and dentro de la plantilla.

2. Mostrar en una tercera tabla todos los Pokémon registrados, ordenados de mayor a menor según su nivel,
utilizando los filtros propios del motor de plantillas de Django.

Adicionalmente, incorporar una columna que enumere automáticamente cada registro y 
mostrar la cantidad total de Pokémon al final de la tabla.

Pista (hacer cambio respectivamente para que funcione en tu plantilla): {{ pokemons|length }}

Adjuntar al correo de entrega un solo archivo PDF llamado nombra_apellido_participacio.pdf con las capturas de pantalla de los resultados.

Asunto: Participación a 1era práctica
Correo: docente.cerseu.unmsm@gmail.com
Hora de entrega: 11:59 pm - 29 Nov

"""
