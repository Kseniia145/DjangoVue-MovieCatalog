from django.db import models

class Genre(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Жанр'
        verbose_name_plural = 'Жанри'

class Director(models.Model):
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Режисер'
        verbose_name_plural = 'Режисери'

class Movie(models.Model):
    title = models.CharField(max_length=200, verbose_name='Назва українською')
    original_title = models.CharField(max_length=200, blank=True, null=True, verbose_name='Оригінальна назва')
    description = models.TextField(verbose_name='Опис')
    release_year = models.IntegerField(verbose_name='Рік виходу')
    genre = models.ForeignKey(Genre, on_delete=models.CASCADE, related_name='movies', verbose_name='Жанр')
    director = models.ForeignKey(Director, on_delete=models.CASCADE, related_name='movies', verbose_name='Режисер')
    poster_url = models.URLField(max_length=500, blank=True, null=True, verbose_name='Посилання на постер')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-release_year', 'title']
        verbose_name = 'Фільм'
        verbose_name_plural = 'Фільми'

    def __str__(self):
        return self.title





