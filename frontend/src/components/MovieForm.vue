<template>
  <div class="modal-overlay" @click.self="closeModal">
    <div class="modal-content">
      <div class="modal-header">
        <h2>{{ isEdit ? 'Редагувати фільм' : 'Додати фільм' }}</h2>
        <button @click="closeModal" class="close-btn">&times;</button>
      </div>
      <form @submit.prevent="handleSubmit">
        <div class="form-group">
          <label>Назва</label>
          <input v-model="formData.title" type="text" required />
        </div>
        <div class="form-group">
          <label>Опис</label>
          <textarea v-model="formData.description" rows="5" required></textarea>
        </div>
        <div class="form-group">
          <label>Рік виходу</label>
          <input v-model.number="formData.release_year" type="number" required min="1900" :max="new Date().getFullYear()" />
        </div>
        <div class="form-group">
          <label>Жанр</label>
          <select v-model.number="formData.genre_id" required>
            <option value="">Оберіть жанр</option>
            <option v-for="genre in genres" :key="genre.id" :value="genre.id">
              {{ genre.name }}
            </option>
          </select>
        </div>
        <div class="form-group">
          <label>Режисер</label>
          <select v-model.number="formData.director_id" required>
            <option value="">Оберіть режисера</option>
            <option v-for="director in directors" :key="director.id" :value="director.id">
              {{ director.name }}
            </option>
          </select>
        </div>
        <div class="form-actions">
          <button type="button" @click="closeModal" class="btn-cancel">Скасувати</button>
          <button type="submit" class="btn-submit">{{ isEdit ? 'Зберегти' : 'Додати' }}</button>
        </div>
      </form>
    </div>
  </div>
</template>

<script>
import { mapState } from 'vuex'
import api from '../services/api'

export default {
  name: 'MovieForm',
  props: {
    movie: {
      type: Object,
      default: null
    }
  },
  data() {
    return {
      formData: {
        title: '',
        description: '',
        release_year: new Date().getFullYear(),
        genre_id: null,
        director_id: null
      }
    }
  },
  computed: {
    ...mapState(['genres', 'directors']),
    isEdit() {
      return !!this.movie
    }
  },
  watch: {
    movie: {
      immediate: true,
      handler(newMovie) {
        if (newMovie) {
          this.formData = {
            title: newMovie.title,
            description: newMovie.description,
            release_year: newMovie.release_year,
            genre_id: newMovie.genre.id,
            director_id: newMovie.director.id
          }
        } else {
          this.resetForm()
        }
      }
    }
  },
  methods: {
    resetForm() {
      this.formData = {
        title: '',
        description: '',
        release_year: new Date().getFullYear(),
        genre_id: null,
        director_id: null
      }
    },
    closeModal() {
      this.$emit('close')
    },
    async handleSubmit() {
      try {
        if (this.isEdit) {
          await api.put(`/movies/${this.movie.id}/`, this.formData)
        } else {
          await api.post('/movies/', this.formData)
        }
        this.$emit('saved')
        this.closeModal()
        await this.$store.dispatch('fetchMovies')
      } catch (error) {
        alert('Помилка при збереженні фільму')
        console.error(error)
      }
    }
  }
}
</script>

<style scoped>
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.5);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 1000;
}

.modal-content {
  background: white;
  border-radius: 8px;
  padding: 2rem;
  max-width: 600px;
  width: 90%;
  max-height: 90vh;
  overflow-y: auto;
}

.modal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 1.5rem;
}

.modal-header h2 {
  margin: 0;
  color: #2c3e50;
}

.close-btn {
  background: none;
  border: none;
  font-size: 2rem;
  cursor: pointer;
  color: #7f8c8d;
}

.form-group {
  margin-bottom: 1.5rem;
}

.form-group label {
  display: block;
  margin-bottom: 0.5rem;
  color: #34495e;
  font-weight: 500;
}

.form-group input,
.form-group textarea,
.form-group select {
  width: 100%;
  padding: 0.75rem;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 1rem;
  font-family: inherit;
}

.form-actions {
  display: flex;
  gap: 1rem;
  justify-content: flex-end;
  margin-top: 2rem;
}

.btn-cancel {
  background: #95a5a6;
  color: white;
  border: none;
  padding: 0.75rem 1.5rem;
  border-radius: 4px;
  cursor: pointer;
}

.btn-submit {
  background: #3498db;
  color: white;
  border: none;
  padding: 0.75rem 1.5rem;
  border-radius: 4px;
  cursor: pointer;
}
</style>






