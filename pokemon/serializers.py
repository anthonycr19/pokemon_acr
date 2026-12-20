from rest_framework import serializers

from pokemon.models import EspeciePokemon

class PokemonSerializer(serializers.ModelSerializer):
    class Meta:
        model = EspeciePokemon
        fields = '__all__'
