from django.contrib import admin
from .models import Entrenador, EspeciePokemon, PokemonCapturado

# Register your models here.

#admin.site.register([PokemonCapturado])

@admin.register(Entrenador)
class EntrenadorAdmin(admin.ModelAdmin):

    list_display = ('id', 'nombre', 'region')
    list_filter = ("region",)
    search_fields = ("nombre", "region")
    fields = ("region", "nombre")
    ordering = ("nombre",)
    list_per_page = 4
    readonly_fields = ("id",)

@admin.register(EspeciePokemon)
class EspeciePokemonAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'numero_pokedex')
    search_fields = ("nombre",)


@admin.register(PokemonCapturado)
class PokemonCapturadoAdmin(admin.ModelAdmin):
    list_display = ('id', 'entrenador', 'especie', 'apodo', 'nivel')
