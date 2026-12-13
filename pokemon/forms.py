from django.forms import ModelForm
from django import forms
from pokemon.models import EspeciePokemon


class PokemonForm(ModelForm):
    class Meta:
        model = EspeciePokemon
        fields = '__all__'
        widgets = {
            "nombre": forms.TextInput(attrs={"class": "form-control w-25"}),
            "numero_pokedex": forms.NumberInput(attrs={"class": "form-control w-25"}),
        }


