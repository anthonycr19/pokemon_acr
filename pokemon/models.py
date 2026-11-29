from django.db import models

# Create your models here.

class Entrenador(models.Model):
    nombre = models.CharField(max_length=100)
    region = models.CharField(max_length=50)

    def __str__(self):
        return "{} es de {}".format(self.nombre, self.region)


class EspeciePokemon(models.Model):
    nombre = models.CharField(max_length=80)
    numero_pokedex = models.PositiveIntegerField(unique=True)

    def __str__(self):
        return self.nombre


class PokemonCapturado(models.Model):
    entrenador = models.ForeignKey(Entrenador, on_delete=models.CASCADE)
    especie = models.ForeignKey(EspeciePokemon, on_delete=models.PROTECT)
    apodo = models.CharField(max_length=80, blank=True)
    nivel = models.PositiveIntegerField(default=1)
