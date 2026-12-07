from django.urls import path
from . import views

urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("<int:pk>/", views.detalle_pokemon, name="detalle"),
    path("lista_pokemon/", views.lista_pokemon, name="lista_pokemon"),
    path("lista_pokemon_datos_en_duro/", views.lista_pokemon_datos_en_duro, name="lista_pokemon_datos_en_duro"),
    path("lista_entrenadores/", views.lista_entrenadores, name="lista_entrenadores"),
    path("pokemon_bienvenida/", views.pokemon, name="pokemon_welcome"),
]
