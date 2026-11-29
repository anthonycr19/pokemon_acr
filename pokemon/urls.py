from django.urls import path
from . import views

urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("<int:pk>/", views.detalle, name="detalle"),
    path("pokemon_list/", views.pokemon_list, name="pokemon_list"),
    path("pokemon_bienvenida/", views.pokemon, name="pokemon_welcome"),
]