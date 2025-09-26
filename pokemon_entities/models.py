from django.db import models  # noqa F401
from django.utils import timezone


# your models here


class Pokemon(models.Model):
    title = models.CharField(max_length=200, verbose_name='Название покемона')
    title_en = models.CharField(
        max_length=200,
        blank=True,
        verbose_name='Название покемона на английском'
    )
    title_jp = models.CharField(
        max_length=200,
        blank=True,
        verbose_name='Название покемона на японском'
    )
    photo = models.ImageField(
        upload_to="pokemons",
        null=True,
        verbose_name='Изображение покемона'
    )
    description = models.TextField(blank=True, verbose_name='Описание')
    previous_evolution = models.ForeignKey(
        'self',
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name='next_evolutions',
        verbose_name='Предыдущая эволюция покемона'
    )

    def __str__(self):
        return f'{self.title}'


class PokemonEntity(models.Model):
    latitude = models.FloatField(verbose_name='Широта')
    longitude = models.FloatField(verbose_name='Долгота')
    pokemon = models.ForeignKey(
        Pokemon,
        on_delete=models.CASCADE,
        related_name="entities",
        verbose_name='Покемон'
    )
    appeared_at = models.DateTimeField(
        default=timezone.now, verbose_name='Время и дата появления')
    disappeared_at = models.DateTimeField(
        default=timezone.now, verbose_name='Время и дата исчезновения')
    health = models.IntegerField(
        null=True, blank=True, verbose_name='Здоровье')
    strength = models.IntegerField(null=True, blank=True, verbose_name='Сила')
    defence = models.IntegerField(null=True, blank=True, verbose_name='Защита')
    level = models.IntegerField(null=True, blank=True, verbose_name='Уровень')
    stamina = models.IntegerField(
        null=True, blank=True, verbose_name='Выносливость')

    def __str__(self):
        return f'{self.pokemon.title}'
