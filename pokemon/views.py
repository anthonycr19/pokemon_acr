from django.db.models import F, Q
from django.shortcuts import render, get_object_or_404
from django.http import Http404, HttpResponse
from django.shortcuts import render, redirect
from rest_framework.permissions import IsAuthenticated

from pokemon.forms import PokemonForm
# Create your views here.

from pokemon.models import Entrenador, EspeciePokemon, PokemonCapturado

from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView

from django.urls import reverse_lazy

from django.core import serializers as ssr

from pokemon.serializers import PokemonSerializer

from rest_framework import status
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes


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

POKEMON_REGISTRADOS = [
    {'nombre': 'Charmander', 'numero_pokedex': '4', 'region': 'Kanto', 'nivel': 4},
    {'nombre': 'Ditto', 'numero_pokedex': '132', 'region': 'Kanto', 'nivel': 40},
    {'nombre': 'Pikachu', 'numero_pokedex': '25', 'region': 'Kanto', 'nivel': 24},
    {'nombre': 'Geodude', 'numero_pokedex': '74', 'region': '', 'nivel': 16},
    {'nombre': 'Bulbasaur', 'numero_pokedex': '1', 'region': 'Kanto', 'nivel': 12},
    {'nombre': 'Squirtle', 'numero_pokedex': '7', 'region': 'Kanto', 'nivel': 18},
    {'nombre': 'Pidgeotto', 'numero_pokedex': '17', 'region': 'Kanto', 'nivel': 32},
]


def lista_pokemon_datos_en_duro(request):
    return render(request, 'pokemon/lista_pokemon_datos_en_duro.html', {
        'data': POKEMON_REGISTRADOS,
        'total': len(POKEMON_REGISTRADOS),
    })


def lista_pokemon(request):

    #1. Obtener todos los registros de una tabla
    especies = EspeciePokemon.objects.all()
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
    #especies = EspeciePokemon.objects.order_by('nombre')[:3]
    #POKEMON_REGISTRADOS = EspeciePokemon.objects.order_by('numero_pokedex')[:3]

    # 9. Contar registros
    total = EspeciePokemon.objects.count()
    #total = EspeciePokemon.objects.filter(numero_pokedex__gt=30).count()

    # 10. Consultar modelos relacionados
    # PokemonCapturado.objects.filter(entrenador__nombre='Ash')
    # PokemonCapturado.objects.filter(especie__nombre='Pikachu')

    # 11. Actualizar datos
    # PokemonCapturado.objects.filter(apodo='Pika').update(nivel=45)

    # 12. Eliminar registros
    # PokemonCapturado.objects.filter(apodo='Pika').delete()

    """Consultas complejas"""
    #query = Q(nombre__startswith="Char") | Q(nombre__startswith="Pika")
    #especies = EspeciePokemon.objects.filter(query)

    """Negar Q"""
    #query = Q(nombre__startswith="Char") & ~Q(numero_pokedex=149)
    #especies = EspeciePokemon.objects.filter(query, numero_pokedex__gte=35)

    """Error de consulta (Django no lo va a poder ejecutar)"""
    #query = Q(nombre__startswith="Char") & Q(nombre__startswith="Blas")
    #especies = EspeciePokemon.objects.filter(numero_pokedex=35, query)

    """Crear ORM compleja que termina con 'e'"""
    #query = Q(nombre__iendswith='e') & Q(numero_pokedex__gt=40)
    #especies = EspeciePokemon.objects.filter(query)

    """Uso de F()"""

    #PokemonCapturado.objects.filter(nivel__lt=100).update(
    #    nivel=F("nivel") + 10
    #)

    return render(request, 'pokemon/lista_pokemon.html', context={'data': especies, 'total': total})


def lista_entrenadores(request):
    entrenadores = [
        {'nombre': 'Lucía Torres', 'region': 'Kanto'},
        {'nombre': 'Mateo Ríos', 'region': 'Hoenn'},
        {'nombre': 'Valeria Soto', 'region': 'Sinnoh'},
        {'nombre': 'Diego Cruz', 'region': ''},
    ]

    return render(request, 'entrenadores/lista_entrenadores.html', {'entrenadores': entrenadores})

def pokemon_delete(request, numero_pokedex):

    PokemonCapturado.objects.filter(especie_id=numero_pokedex).delete()
    pokemon = EspeciePokemon.objects.get(numero_pokedex=numero_pokedex)
    pokemon.delete()

    return redirect('lista_pokemon')


def pokemon_edit(request, numero_pokedex):
    pokemon = EspeciePokemon.objects.get(numero_pokedex=numero_pokedex)

    form = PokemonForm(initial={'nombre': pokemon.nombre, 'numero_pokedex': pokemon.numero_pokedex})

    if request.method == 'POST':
        form = PokemonForm(request.POST, instance= pokemon)
        if form.is_valid():
            form.save()
            return redirect('lista_pokemon')

    return render(request, 'pokemon/pokemon_edit.html', {'form': form})

def pokemon_create(request):
    if request.method == "POST":
        form = PokemonForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_pokemon')
    else:
        form = PokemonForm()

    return render(request, 'pokemon/pokemon_create.html', {'form': form})


def pokemon_detail(request, numero_pokedex):
    pokemon = get_object_or_404(EspeciePokemon, numero_pokedex=numero_pokedex)

    context = {
        'pokemon': pokemon
    }

    return render(request, 'pokemon/pokemon_detail.html', context)


def pokemon_search(request):
    query = request.GET.get('q', '')
    print("Queryyy: {}".format(query))

    filtro = (
        Q(nombre__icontains=query)
    )

    especies = EspeciePokemon.objects.filter(filtro)
    total = EspeciePokemon.objects.filter(filtro).count()

    return render(request, 'pokemon/pokemon_search.html', context={'data': especies, 'total': total})


"""Vistas basadas en clases"""

class PokemonListVBC(ListView):
    model = EspeciePokemon
    template_name = "pokemon/pokemon_list_vc.html"


class PokemonCreateVBC(CreateView):
    model = EspeciePokemon
    form_class = PokemonForm
    template_name = 'pokemon/pokemon_create.html'
    success_url = reverse_lazy('pokemon_list_vbc')

class PokemonPrimeraParteListVBC(ListView):
    model = EspeciePokemon
    template_name = "pokemon/pokemon_primera_parte.html"
    queryset = EspeciePokemon.objects.filter(numero_pokedex__lte=50).order_by("nombre")

class PokemonUpdateVBC(UpdateView):
    model = EspeciePokemon
    form_class = PokemonForm
    template_name = "pokemon/pokemon_update_vc.html"
    success_url = reverse_lazy('pokemon_list_vbc')

    # Este método lo utilizamos cuando el valor por el que queremos eliminar no es el id del modelo
    def get_object(self, queryset=None):
        return get_object_or_404(EspeciePokemon, numero_pokedex=self.kwargs['numero_pokedex'])


class PokemonDeleteVBC(DeleteView):
    model = EspeciePokemon
    template_name = "pokemon/pokemon_confirm_delete.html"
    success_url = reverse_lazy('pokemon_list_vbc')

    # Este método lo utilizamos cuando el valor por el que queremos editar no es el id del modelo
    def get_object(self, queryset=None):
        return get_object_or_404(EspeciePokemon, numero_pokedex=self.kwargs['numero_pokedex'])


class PokemonDetailVBC(DetailView):
    model = EspeciePokemon
    template_name = "pokemon/pokemon_detail_vbc.html"
    context_object_name = "pokemon"

    def get_object(self, queryset=None):
        return get_object_or_404(
            EspeciePokemon,
            numero_pokedex=self.kwargs['numero_pokedex']
        )


""" Serializers """

def ListPokemonSerializers(request):
    list_pokemon = ssr.serialize('json', EspeciePokemon.objects.all())

    return HttpResponse(list_pokemon, content_type='application/json')


""" APIs DRF"""
@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def pokemon_api_view(request):
    if request.method == 'GET':
        print("Ingresó a GET")
        queryset = EspeciePokemon.objects.all()
        serializers_class = PokemonSerializer(queryset, many=True)

        return Response(serializers_class.data, status=status.HTTP_200_OK)

    elif request.method == 'POST':
        print("DATA POKEMON: {}".format(request.data))
        serializers_class = PokemonSerializer(data=request.data)
        if serializers_class.is_valid():
            serializers_class.save()
            return Response(serializers_class.data, status=status.HTTP_201_CREATED)

        return Response(serializers_class.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
@permission_classes([IsAuthenticated])
def pokemon_details_view(request, pk):
    pokemon = EspeciePokemon.objects.get(id=pk)

    if pokemon:
        if request.method == 'GET':
            serializers_class = PokemonSerializer(pokemon)
            return Response(serializers_class.data, status=status.HTTP_200_OK)

        elif request.method == 'PUT':
            serializers_class = PokemonSerializer(pokemon, data=request.data)
            if serializers_class.is_valid():
                serializers_class.save()
                return Response(serializers_class.data, status=status.HTTP_202_ACCEPTED)
            return Response(serializers_class.errors, status=status.HTTP_400_BAD_REQUEST)

        elif request.method == 'DELETE':
            pokemon.delete()
            return Response("El pokemon se ha eliminado correctamente de la BD", status=status.HTTP_202_ACCEPTED)



"""
Participación:

1. Implementar una vista basada en clases que permita listar los
# Pokémon cuyo número de Pokédex se encuentre entre el 101 y el 150,
# ordenados por número de Pokédex de mayor a menor.

Requisitos:
- Utilizar ListView y el atributo queryset.
- Mostrar los resultados en una tabla utilizando Bootstrap.
- Mostrar la cantidad total de Pokémon encontrados.

# | Componente | Nombre                         |
# |------------|--------------------------------|
# | View       | PokemonTerceraParteListVBC     |
# | URL        | pokemon_tercera_parte_vbc/      |
# | Template   | pokemon_tercera_parte.html      |

Tomar de referencia: Se ha dejado implementada la vista PokemonPrimeraParteListVBC
como ejemplo del uso del atributo queryset en vistas basadas en clases. 
Utilizarla como guía para desarrollar este ejercicio.

2. Implementar una vista basada en clases que permita registrar nuevos entrenadores desde el aplicativo web.
Requisitos:
- Utilizar CreateView y ModelForm.
- Incorporar los botones Guardar y Cancelar.
- Redireccionar al listado de entrenadores después del registro.

# | Componente | Nombre                         |
# |------------|--------------------------------|
# | View       | EntrenadorCreateVBC            |
# | URL        | entrenador_create_vbc/         |
# | Template   | entrenador_create.html         |

# CONSIDERACIONES:
# - Mantener el diseño del aplicativo desarrollado en clase.
# - Reutilizar las plantillas y componentes existentes.
# - Subir los cambios a tu repositorio repositorio Git.

Adjuntar al correo de entrega tu archivo PDF llamado nombra_apellido_participacion.pdf con las capturas 
de pantalla necesarias de los resultados que se verán en el navegador de tu proyecto: pokemon_manager.

Asunto: Participación para 2da práctica
Correo: docente.cerseu.unmsm@gmail.com
Hora de entrega: 11:59 pm - 13 de Dic

"""
