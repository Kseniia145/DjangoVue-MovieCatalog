<template>
  <div class="home">
    <div class="container">
      <div class="filters">
        <input 
          v-model="searchQuery" 
          @input="handleSearch"
          type="text" 
          placeholder="Пошук за назвою..."
          class="search-input"
        />
        <select v-model="selectedGenre" @change="handleFilter" class="filter-select">
          <option value="">Всі жанри</option>
          <template v-for="(genre, index) in validGenres" :key="genre ? genre.id : `genre-${index}`">
            <option v-if="genre && genre.id" :value="genre.id">
              {{ genre.name }}
            </option>
          </template>
        </select>
        <select v-model="selectedDirector" @change="handleFilter" class="filter-select">
          <option value="">Всі режисери</option>
          <template v-for="(director, index) in validDirectors" :key="director ? director.id : `director-${index}`">
            <option v-if="director && director.id" :value="director.id">
              {{ director.name }}
            </option>
          </template>
        </select>
        <button v-if="isAdmin" @click="showCreateModal = true" class="btn-primary">
          Додати фільм
        </button>
      </div>

      <MovieForm 
        v-if="showCreateModal" 
        @close="showCreateModal = false"
        @saved="handleMovieSaved"
      />

      <div class="movies-grid">
        <template v-for="(movie, index) in validMovies" :key="movie ? movie.id : `movie-${index}`">
          <div 
            v-if="movie && movie.id"
            class="movie-card"
            @click="$router.push(`/movie/${movie.id}`)"
          >
            <div class="poster-wrapper">
              <img 
                v-if="movie.poster_url && !imageError[movie.id]"
                :src="movie.poster_url" 
                :alt="movie.title"
                class="movie-poster"
                @error="handleImageError($event, movie.id)"
                @load="handleImageLoad"
                loading="lazy"
              />
              <div class="movie-poster-placeholder" v-if="!movie.poster_url || imageError[movie.id]">
                <span>Немає зображення</span>
              </div>
            </div>
            <h3>{{ movie.title }}</h3>
            <p class="original-title" v-if="movie.original_title">{{ movie.original_title }}</p>
            <p class="year">{{ movie.release_year }}</p>
            <p class="genre" v-if="movie.genre && movie.genre.name">{{ movie.genre.name }}</p>
            <p class="director" v-if="movie.director && movie.director.name">{{ movie.director.name }}</p>
          </div>
        </template>
        <div v-if="validMovies.length === 0" class="no-movies">
          <p>Фільми не знайдено</p>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { mapGetters, mapState } from 'vuex'
import MovieForm from '../components/MovieForm.vue'

export default {
  components: {
    MovieForm
  },
  name: 'Home',
  data() {
    return {
      searchQuery: '',
      selectedGenre: '',
      selectedDirector: '',
      showCreateModal: false,
      imageError: {}
    }
  },
  computed: {
    ...mapGetters(['isAdmin']),
    movies() {
      const movies = this.$store.state.movies
      return Array.isArray(movies) ? movies : []
    },
    genres() {
      const genres = this.$store.state.genres
      return Array.isArray(genres) ? genres : []
    },
    directors() {
      const directors = this.$store.state.directors
      return Array.isArray(directors) ? directors : []
    },
    validMovies() {
      if (!this.movies || !Array.isArray(this.movies)) return []
      return this.movies.filter(movie => {
        return movie !== null && 
               movie !== undefined && 
               typeof movie === 'object' && 
               movie.id !== null && 
               movie.id !== undefined
      })
    },
    validGenres() {
      if (!this.genres || !Array.isArray(this.genres)) return []
      return this.genres.filter(genre => {
        return genre !== null && 
               genre !== undefined && 
               typeof genre === 'object' && 
               genre.id !== null && 
               genre.id !== undefined
      })
    },
    validDirectors() {
      if (!this.directors || !Array.isArray(this.directors)) return []
      return this.directors.filter(director => {
        return director !== null && 
               director !== undefined && 
               typeof director === 'object' && 
               director.id !== null && 
               director.id !== undefined
      })
    }
  },
  async mounted() {
    await this.$store.dispatch('fetchGenres')
    await this.$store.dispatch('fetchDirectors')
    await this.$store.dispatch('fetchMovies')
    // Діагностика
    console.log('=== Діагностика фільмів ===')
    console.log('Всього фільмів:', this.validMovies.length)
    if (this.validMovies.length > 0) {
      console.log('Перші 5 фільмів:')
      this.validMovies.slice(0, 5).forEach((movie, index) => {
        console.log(`${index + 1}. ${movie.title}:`, {
          has_poster_url: !!movie.poster_url,
          poster_url: movie.poster_url || 'Немає URL'
        })
      })
    }
  },
  methods: {
    async handleSearch() {
      this.$store.commit('SET_FILTER', { key: 'search', value: this.searchQuery })
      await this.$store.dispatch('fetchMovies')
    },
    async handleFilter() {
      this.$store.commit('SET_FILTER', { key: 'genre', value: this.selectedGenre })
      this.$store.commit('SET_FILTER', { key: 'director', value: this.selectedDirector })
      await this.$store.dispatch('fetchMovies')
    },
    handleMovieSaved() {
      this.showCreateModal = false
    },
    handleImageError(event, movieId) {
      console.error('Image load error for movie ID:', movieId, 'URL:', event.target.src)
      if (movieId) {
        this.imageError[movieId] = true
      }
      event.target.style.display = 'none'
    },
    handleImageLoad(event) {
      console.log('Image loaded successfully:', event.target.src)
    }
  }
}
</script>

<style scoped>
.home {
  padding: 2rem 0;
}

.container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 2rem;
}

.filters {
  display: flex;
  gap: 1rem;
  margin-bottom: 2rem;
  flex-wrap: wrap;
}

.search-input, .filter-select {
  padding: 0.75rem;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 1rem;
}

.search-input {
  flex: 1;
  min-width: 200px;
}

.filter-select {
  min-width: 150px;
}

.btn-primary {
  background: #3498db;
  color: white;
  border: none;
  padding: 0.75rem 1.5rem;
  border-radius: 4px;
  cursor: pointer;
}

.movies-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
  gap: 1.5rem;
}

.movie-card {
  background: white;
  padding: 0;
  border-radius: 8px;
  box-shadow: 0 2px 4px rgba(0,0,0,0.1);
  cursor: pointer;
  transition: transform 0.2s;
  overflow: hidden;
  display: flex;
  flex-direction: column;
}

.poster-wrapper {
  width: 100%;
  height: 400px;
  position: relative;
  overflow: hidden;
  background: #ecf0f1;
}

.movie-poster {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
}

.movie-poster-placeholder {
  width: 100%;
  height: 400px;
  background: #ecf0f1;
  display: none;
  align-items: center;
  justify-content: center;
  color: #7f8c8d;
}

.movie-poster-placeholder.show {
  display: flex;
}

.movie-card > h3,
.movie-card > p {
  padding: 0 1.5rem;
}

.movie-card > h3 {
  margin-top: 1rem;
}

.movie-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 4px 8px rgba(0,0,0,0.15);
}

.movie-card h3 {
  margin-bottom: 0.5rem;
  color: #2c3e50;
}

.original-title {
  color: #95a5a6;
  font-size: 0.85rem;
  font-style: italic;
  margin-bottom: 0.5rem;
}

.year {
  color: #7f8c8d;
  font-size: 0.9rem;
  margin-bottom: 0.5rem;
}

.genre, .director {
  color: #34495e;
  font-size: 0.9rem;
  margin-bottom: 0.25rem;
}

.no-movies {
  grid-column: 1 / -1;
  text-align: center;
  padding: 2rem;
  color: #7f8c8d;
}
</style>

