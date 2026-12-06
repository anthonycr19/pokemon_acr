from django.shortcuts import render
from django.http import Http404, HttpResponse
# Create your views here.

from pokemon.models import Entrenador, EspeciePokemon, PokemonCapturado

def inicio(request):
    return HttpResponse("Bienvenido a Pókemon Trainer Manager")


def detalle_pokemon(request, pk):
    for pokemon_registrado in POKEMON_REGISTRADOS:
        if pokemon_registrado['numero_pokedex'] == str(pk):
            return render(request, 'pokemon/detalle_pokemon.html', {'pokemon': pokemon_registrado})

    raise Http404('Pokémon no encontrado.')

def pokemon(request):
    data_mensaje = {
        "titulo": "Bienvenido a Pokémon Trainer Manager",
    }

    return render(request, "pokemon/bienvenida.html", data_mensaje)

# POKEMON_REGISTRADOS = [
#     {'nombre': 'Charmander', 'numero_pokedex': '4', 'region': 'Kanto', 'nivel': 4},
#     {'nombre': 'Ditto', 'numero_pokedex': '132', 'region': 'Kanto', 'nivel': 40},
#     {'nombre': 'Pikachu', 'numero_pokedex': '25', 'region': 'Kanto', 'nivel': 24},
#     {'nombre': 'Geodude', 'numero_pokedex': '74', 'region': '', 'nivel': 16},
#     {'nombre': 'Bulbasaur', 'numero_pokedex': '1', 'region': 'Kanto', 'nivel': 12},
#     {'nombre': 'Squirtle', 'numero_pokedex': '7', 'region': 'Kanto', 'nivel': 18},
#     {'nombre': 'Pidgeotto', 'numero_pokedex': '17', 'region': 'Kanto', 'nivel': 32},
# ]


def lista_pokemon(request):

    #Obtener todos los registros de una tabla
    #POKEMON_REGISTRADOS = EspeciePokemon.objects.all()
    # Obtener todos los entrenadores:
    #entrenadores = Entrenador.objects.all()

    #2. Insertar datos
    #EspeciePokemon.objects.create(nombre='Snorlax', numero_pokedex=143)
    #EspeciePokemon.objects.create(nombre='Charmander', numero_pokedex=4)
    #EspeciePokemon.objects.create(nombre='Squirtle', numero_pokedex=7)

    #Entrenador.objects.create(nombre='Serena', region='Kalos')

    # Insertar mediante save()
    #entrenador = Entrenador(nombre='Gary Oak', region='Kanto')
    #entrenador.save()

    # Insertar registros relacionados
    #entrenador = Entrenador.objects.get(nombre='Ash')
    #especie = EspeciePokemon.objects.get(nombre='Pikachu')
    #PokemonCapturado.objects.create(entrenador=entrenador, especie=especie, apodo='Pika', nivel=40)
    #PokemonCapturado.objects.create(entrenador=Entrenador.objects.get(nombre='Misty'), especie=EspeciePokemon.objects.get(nombre='Squirtle'), apodo='Aqua', nivel=32)

    # 3. Filtrar datos
    #POKEMON_REGISTRADOS = EspeciePokemon.objects.filter(nombre='Squirtle', numero_pokedex=7)

    # 4. Filtros de coincidencia
    #POKEMON_REGISTRADOS = EspeciePokemon.objects.filter(nombre__contains='Char')
    #POKEMON_REGISTRADOS = EspeciePokemon.objects.filter(nombre__icontains='char')

    # 5. Obtener un único registro (No usar el for en estos casos en la plantilla)
    #POKEMON_REGISTRADOS = EspeciePokemon.objects.get(numero_pokedex=25)

    # 6. Operadores de comparación
    # Mayor que
    #POKEMON_REGISTRADOS = EspeciePokemon.objects.filter(numero_pokedex__gt=30)
    # Mayor o igual que
    #POKEMON_REGISTRADOS = EspeciePokemon.objects.filter(numero_pokedex__gte=25)
    # Menor que
    # POKEMON_REGISTRADOS = EspeciePokemon.objects.filter(numero_pokedex__lt=25)
    # Menor o igual que
    #POKEMON_REGISTRADOS = EspeciePokemon.objects.filter(numero_pokedex__lte=25)
    # Tener datos en un rango
    #POKEMON_REGISTRADOS = EspeciePokemon.objects.filter(numero_pokedex__range=(20, 50))

    # 7. Ordenar datos
    #POKEMON_REGISTRADOS = EspeciePokemon.objects.order_by('nombre')
    # De forma inversa
    #POKEMON_REGISTRADOS = EspeciePokemon.objects.order_by('-numero_pokedex')

    # 8. Limitar resultados
    POKEMON_REGISTRADOS = EspeciePokemon.objects.order_by('nombre')[:3]
    #POKEMON_REGISTRADOS = EspeciePokemon.objects.order_by('numero_pokedex')[:3]

    # 9. Contar registros
    total = EspeciePokemon.objects.count()
    #total = EspeciePokemon.objects.filter(numero_pokedex__gt=30).count()

    # 10. Consultar modelos relacionados
    # PokemonCapturado.objects.filter(entrenador__nombre='Ash')
    # PokemonCapturado.objects.filter(especie__nombre='Pikachu')

    # 11. Actualizar datos
    PokemonCapturado.objects.filter(apodo='Pika').update(nivel=45)

    # 12. Eliminar registros
    PokemonCapturado.objects.filter(apodo='Pika').delete()

    return render(request, 'pokemon/lista_pokemon.html', context={'data': POKEMON_REGISTRADOS, 'total': total})


def lista_entrenadores(request):
    entrenadores = [
        {'nombre': 'Lucía Torres', 'region': 'Kanto'},
        {'nombre': 'Mateo Ríos', 'region': 'Hoenn'},
        {'nombre': 'Valeria Soto', 'region': 'Sinnoh'},
        {'nombre': 'Diego Cruz', 'region': ''},
    ]

    return render(request, 'entrenadores/lista_entrenadores.html', {'entrenadores': entrenadores})


"""
Participación:

Realizar en el archivo lista_pokemon.html las siguientes tablas:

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
