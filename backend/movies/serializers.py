from rest_framework import serializers
from .models import Movie, Genre, Director

class GenreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = ['id', 'name']

class DirectorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Director
        fields = ['id', 'name']

class MovieSerializer(serializers.ModelSerializer):
    genre = GenreSerializer(read_only=True)
    genre_id = serializers.PrimaryKeyRelatedField(
        queryset=Genre.objects.all(),
        source='genre',
        write_only=True
    )
    director = DirectorSerializer(read_only=True)
    director_id = serializers.PrimaryKeyRelatedField(
        queryset=Director.objects.all(),
        source='director',
        write_only=True
    )

    class Meta:
        model = Movie
        fields = ['id', 'title', 'original_title', 'description', 'release_year', 
                  'genre', 'genre_id', 'director', 'director_id',
                  'poster_url', 'created_at', 'updated_at']





