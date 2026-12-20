from django.urls import path
from . import views

urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("<int:pk>/", views.detalle_pokemon, name="detalle"),
    path("lista_pokemon/", views.lista_pokemon, name="lista_pokemon"),
    path("lista_pokemon_datos_en_duro/", views.lista_pokemon_datos_en_duro, name="lista_pokemon_datos_en_duro"),
    path("lista_entrenadores/", views.lista_entrenadores, name="lista_entrenadores"),
    path("pokemon_bienvenida/", views.pokemon, name="pokemon_welcome"),

    path('pokemon_delete/<int:numero_pokedex>', views.pokemon_delete, name="pokemon_delete"),
    path('pokemon_edit/<int:numero_pokedex>', views.pokemon_edit, name="pokemon_edit"),
    path('pokemon_create/', views.pokemon_create, name="pokemon_create"),
    path('pokemon_detail/<int:numero_pokedex>', views.pokemon_detail, name="pokemon_detail"),
    path('pokemon_search/', views.pokemon_search, name="pokemon_search"),

    #URLs para las VBC
    path('pokemon_list_vbc/', views.PokemonListVBC.as_view(), name="pokemon_list_vbc"),
    path('pokemon_create_vbc', views.PokemonCreateVBC.as_view(), name="pokemon_create_vbc"),
    path("pokemon_primera_parte_vbc", views.PokemonPrimeraParteListVBC.as_view(), name="pokemon_primera_parte_vbc"),
    path('pokemon_edit_vbc/<int:numero_pokedex>', views.PokemonUpdateVBC.as_view(), name="pokemon_edit_vbc"),
    path('owner_delete_vbc/<int:numero_pokedex>', views.PokemonDeleteVBC.as_view(), name="pokemon_delete_vbc"),
    path('pokemon_detail_vbc/<int:numero_pokedex>', views.PokemonDetailVBC.as_view(), name="pokemon_detail_vbc"),

    # URLs Serializers
    path('pokemon_list_serializer/', views.ListPokemonSerializers, name="pokemon_list_ssr"),

    #URLs DRF
    path('pokemon_list_drf_def/', views.pokemon_api_view, name="pokemon_list_drf"),
    path('pokemon_detail_drf_def/<int:pk>', views.pokemon_details_view, name="pokemon_detail_drf")
]

