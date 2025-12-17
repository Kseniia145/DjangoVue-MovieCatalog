<template>
  <div class="login">
    <div class="container">
      <div class="login-form">
        <h2>Вхід</h2>
        <form @submit.prevent="handleLogin">
          <div class="form-group">
            <label>Ім'я користувача</label>
            <input v-model="username" type="text" required />
          </div>
          <div class="form-group">
            <label>Пароль</label>
            <input v-model="password" type="password" required />
          </div>
          <button type="submit" class="btn-submit">Увійти</button>
          <p class="error" v-if="error">{{ error }}</p>
        </form>
        <p>Немає акаунту? <router-link to="/register">Зареєструватися</router-link></p>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'Login',
  data() {
    return {
      username: '',
      password: '',
      error: ''
    }
  },
  methods: {
    async handleLogin() {
      try {
        await this.$store.dispatch('login', {
          username: this.username,
          password: this.password
        })
        this.$router.push('/')
      } catch (error) {
        this.error = 'Невірні облікові дані'
      }
    }
  }
}
</script>

<style scoped>
.login {
  padding: 2rem 0;
}

.container {
  max-width: 400px;
  margin: 0 auto;
  padding: 0 2rem;
}

.login-form {
  background: white;
  padding: 2rem;
  border-radius: 8px;
  box-shadow: 0 2px 4px rgba(0,0,0,0.1);
}

.login-form h2 {
  margin-bottom: 1.5rem;
  color: #2c3e50;
}

.form-group {
  margin-bottom: 1rem;
}

.form-group label {
  display: block;
  margin-bottom: 0.5rem;
  color: #34495e;
}

.form-group input {
  width: 100%;
  padding: 0.75rem;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 1rem;
}

.btn-submit {
  width: 100%;
  background: #3498db;
  color: white;
  border: none;
  padding: 0.75rem;
  border-radius: 4px;
  cursor: pointer;
  font-size: 1rem;
  margin-top: 1rem;
}

.error {
  color: #e74c3c;
  margin-top: 1rem;
}
</style>






