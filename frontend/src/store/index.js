import { createStore } from 'vuex'
import api from '../services/api'

export default createStore({
  state: {
    user: null,
    token: localStorage.getItem('access_token') || null,
    movies: [],
    genres: [],
    directors: [],
    filters: {
      genre: null,
      director: null,
      search: ''
    }
  },
  mutations: {
    SET_USER(state, user) {
      state.user = user
    },
    SET_TOKEN(state, token) {
      state.token = token
      if (token) {
        localStorage.setItem('access_token', token)
      } else {
        localStorage.removeItem('access_token')
      }
    },
    SET_MOVIES(state, movies) {
      state.movies = movies
    },
    SET_GENRES(state, genres) {
      state.genres = genres
    },
    SET_DIRECTORS(state, directors) {
      state.directors = directors
    },
    SET_FILTER(state, { key, value }) {
      state.filters[key] = value
    }
  },
  actions: {
    async register({ commit }, credentials) {
      const response = await api.post('/auth/register/', credentials)
      commit('SET_USER', response.data.user)
      commit('SET_TOKEN', response.data.access)
      localStorage.setItem('refresh_token', response.data.refresh)
      return response.data
    },
    async login({ commit }, credentials) {
      const response = await api.post('/auth/login/', credentials)
      commit('SET_USER', response.data.user)
      commit('SET_TOKEN', response.data.access)
      localStorage.setItem('refresh_token', response.data.refresh)
      return response.data
    },
    async logout({ commit }) {
      const refresh = localStorage.getItem('refresh_token')
      if (refresh) {
        try {
          await api.post('/auth/logout/', { refresh })
        } catch (e) {
          console.error('Logout error:', e)
        }
      }
      commit('SET_USER', null)
      commit('SET_TOKEN', null)
      localStorage.removeItem('refresh_token')
    },
    async fetchMovies({ commit, state }) {
      try {
        const params = {}
        if (state.filters.genre) params.genre = state.filters.genre
        if (state.filters.director) params.director = state.filters.director
        if (state.filters.search) params.search = state.filters.search
        
        const response = await api.get('/movies/', { params })
        let movies = []
        if (response.data) {
          if (Array.isArray(response.data.results)) {
            movies = response.data.results
            // Якщо є наступні сторінки, завантажуємо їх
            if (response.data.next) {
              let nextPage = response.data.next
              while (nextPage) {
                try {
                  const nextResponse = await api.get(nextPage.replace('http://localhost:8000/api', ''))
                  if (nextResponse.data && Array.isArray(nextResponse.data.results)) {
                    movies = movies.concat(nextResponse.data.results)
                    nextPage = nextResponse.data.next
                  } else {
                    nextPage = null
                  }
                } catch (e) {
                  console.error('Error loading next page:', e)
                  nextPage = null
                }
              }
            }
          } else if (Array.isArray(response.data)) {
            movies = response.data
          }
        }
        // Діагностика
        console.log('=== API Response ===')
        console.log('Response data structure:', Object.keys(response.data))
        console.log('Movies count:', movies.length)
        if (movies.length > 0) {
          const withPoster = movies.filter(m => m.poster_url).length
          const withoutPoster = movies.length - withPoster
          console.log(`Movies with poster_url: ${withPoster}, without: ${withoutPoster}`)
          console.log('All movies with poster_url:')
          movies.forEach((m, i) => {
            if (m.poster_url) {
              console.log(`${i + 1}. ${m.title}: ${m.poster_url}`)
            } else {
              console.log(`${i + 1}. ${m.title}: НЕМАЄ URL`)
            }
          })
        }
        commit('SET_MOVIES', Array.isArray(movies) ? movies : [])
      } catch (error) {
        console.error('Error fetching movies:', error)
        commit('SET_MOVIES', [])
      }
    },
    async fetchGenres({ commit }) {
      try {
        const response = await api.get('/genres/')
        let genres = []
        if (response.data) {
          if (Array.isArray(response.data.results)) {
            genres = response.data.results
          } else if (Array.isArray(response.data)) {
            genres = response.data
          }
        }
        commit('SET_GENRES', Array.isArray(genres) ? genres : [])
      } catch (error) {
        console.error('Error fetching genres:', error)
        commit('SET_GENRES', [])
      }
    },
    async fetchDirectors({ commit }) {
      try {
        const response = await api.get('/directors/')
        let directors = []
        if (response.data) {
          if (Array.isArray(response.data.results)) {
            directors = response.data.results
          } else if (Array.isArray(response.data)) {
            directors = response.data
          }
        }
        commit('SET_DIRECTORS', Array.isArray(directors) ? directors : [])
      } catch (error) {
        console.error('Error fetching directors:', error)
        commit('SET_DIRECTORS', [])
      }
    }
  },
  getters: {
    isAuthenticated: state => !!state.token,
    isAdmin: state => state.user?.is_staff || false
  }
})



