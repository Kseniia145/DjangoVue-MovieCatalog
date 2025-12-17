<template>
  <div class="movie-detail">
    <div class="container" v-if="movie">
      <div class="movie-header">
        <div class="movie-titles">
          <h1>{{ movie.title }}</h1>
          <p class="original-title" v-if="movie.original_title">{{ movie.original_title }}</p>
        </div>
        <div class="actions" v-if="isAdmin">
          <button @click="showEditModal = true" class="btn-edit">Редагувати</button>
          <button @click="deleteMovie" class="btn-delete">Видалити</button>
        </div>
      </div>

      <MovieForm 
        v-if="showEditModal" 
        :movie="movie"
        @close="showEditModal = false"
        @saved="handleMovieSaved"
      />
      <div class="movie-poster-wrapper">
        <div class="movie-poster-container" v-if="movie.poster_url && !imageError">
          <img 
            :src="movie.poster_url" 
            :alt="movie.title" 
            class="movie-poster-large"
            @error="handleImageError"
            @load="handleImageLoad"
          />
        </div>
        <div class="movie-poster-placeholder" v-else>
          <span>Немає зображення</span>
        </div>
      </div>
      <div class="movie-info">
        <p class="year"><strong>Рік виходу:</strong> {{ movie.release_year }}</p>
        <p class="genre"><strong>Жанр:</strong> {{ movie.genre.name }}</p>
        <p class="director"><strong>Режисер:</strong> {{ movie.director.name }}</p>
      </div>
      <div class="movie-description">
        <h2>Опис</h2>
        <p>{{ movie.description }}</p>
      </div>
      <button @click="$router.push('/')" class="btn-back">Назад до списку</button>
    </div>
  </div>
</template>

<script>
import { mapGetters } from 'vuex'
import api from '../services/api'
import MovieForm from '../components/MovieForm.vue'

export default {
  name: 'MovieDetail',
  components: {
    MovieForm
  },
  data() {
    return {
      movie: null,
      showEditModal: false,
      imageError: false
    }
  },
  computed: {
    ...mapGetters(['isAdmin'])
  },
  async mounted() {
    this.imageError = false
    await this.fetchMovie()
  },
  watch: {
    '$route': {
      handler: async function() {
        this.imageError = false
        await this.fetchMovie()
      },
      immediate: false
    }
  },
  methods: {
    async fetchMovie() {
      try {
        const response = await api.get(`/movies/${this.$route.params.id}/`)
        this.movie = response.data
        this.imageError = false
        console.log('Movie data:', this.movie)
        console.log('Poster URL:', this.movie.poster_url)
      } catch (error) {
        console.error('Error fetching movie:', error)
        this.$router.push('/')
      }
    },
    handleMovieSaved() {
      this.showEditModal = false
      this.imageError = false
      this.fetchMovie()
    },
    async deleteMovie() {
      if (confirm('Ви впевнені, що хочете видалити цей фільм?')) {
        try {
          await api.delete(`/movies/${this.$route.params.id}/`)
          this.$router.push('/')
        } catch (error) {
          alert('Помилка при видаленні фільму')
        }
      }
    },
    handleImageError(event) {
      console.error('Image load error for URL:', event.target.src)
      console.error('Movie poster_url:', this.movie?.poster_url)
      this.imageError = true
      if (event.target) {
        event.target.style.display = 'none'
      }
    },
    handleImageLoad(event) {
      console.log('Image loaded successfully:', event.target.src)
      this.imageError = false
    }
  }
}
</script>

<style scoped>
.movie-detail {
  padding: 2rem 0;
}

.container {
  max-width: 800px;
  margin: 0 auto;
  padding: 0 2rem;
}

.movie-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 2rem;
}

.movie-titles h1 {
  color: #2c3e50;
  margin-bottom: 0.5rem;
}

.movie-titles .original-title {
  color: #95a5a6;
  font-size: 1.1rem;
  font-style: italic;
  margin: 0;
}

.actions {
  display: flex;
  gap: 1rem;
}

.btn-edit, .btn-delete {
  padding: 0.5rem 1rem;
  border: none;
  border-radius: 4px;
  cursor: pointer;
}

.btn-edit {
  background: #3498db;
  color: white;
}

.btn-delete {
  background: #e74c3c;
  color: white;
}

.movie-poster-wrapper {
  width: 100%;
  margin-bottom: 2rem;
}

.movie-poster-container {
  width: 100%;
  text-align: center;
  background: #ecf0f1;
  border-radius: 8px;
  padding: 1rem;
  min-height: 500px;
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: hidden;
}

.movie-poster-large {
  max-width: 100%;
  max-height: 600px;
  width: auto;
  height: auto;
  border-radius: 8px;
  box-shadow: 0 4px 12px rgba(0,0,0,0.15);
  object-fit: contain;
  display: block;
}

.movie-poster-placeholder {
  width: 100%;
  min-height: 500px;
  background: #ecf0f1;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #7f8c8d;
  border-radius: 8px;
  font-size: 1.2rem;
}

.movie-info {
  background: white;
  padding: 1.5rem;
  border-radius: 8px;
  margin-bottom: 2rem;
}

.movie-info p {
  margin-bottom: 0.5rem;
  font-size: 1.1rem;
}

.movie-description {
  background: white;
  padding: 1.5rem;
  border-radius: 8px;
  margin-bottom: 2rem;
}

.movie-description h2 {
  margin-bottom: 1rem;
  color: #2c3e50;
}

.movie-description p {
  line-height: 1.6;
  color: #34495e;
}

.btn-back {
  background: #95a5a6;
  color: white;
  border: none;
  padding: 0.75rem 1.5rem;
  border-radius: 4px;
  cursor: pointer;
}
</style>

