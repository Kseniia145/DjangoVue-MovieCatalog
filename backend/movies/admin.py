from django.contrib import admin
from .models import Movie, Genre, Director

@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ['name']

@admin.register(Director)
class DirectorAdmin(admin.ModelAdmin):
    list_display = ['name']

@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ['title', 'release_year', 'genre', 'director']
    list_filter = ['genre', 'director', 'release_year']
    search_fields = ['title', 'description']






