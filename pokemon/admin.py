from django.contrib import admin
from .models import Entrenador, EspeciePokemon, PokemonCapturado

# Register your models here.

admin.site.register([EspeciePokemon, PokemonCapturado])

@admin.register(Entrenador)
class EntrenadorAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'region')

"""
Participación:

1. Crear el nuevo campo en el modelo y migrarlo a la BD
2. Agregar al admin todos los modelos para que no se vean como registros objets
3. Agregar 5 registros y también mostrarlo en sus capturas

Correo:
Asunto: Participación - A 1era práctica
Hora Límite: 11:00 pm
Adjuntas sus capturas en un archivo pdf: nombre_apellido_participación_01.pdf

"""