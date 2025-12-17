<template>
  <div class="register">
    <div class="container">
      <div class="register-form">
        <h2>Реєстрація</h2>
        <form @submit.prevent="handleRegister">
          <div class="form-group">
            <label>Ім'я користувача</label>
            <input v-model="username" type="text" required />
          </div>
          <div class="form-group">
            <label>Email</label>
            <input v-model="email" type="email" required />
          </div>
          <div class="form-group">
            <label>Пароль</label>
            <input v-model="password" type="password" required minlength="8" />
          </div>
          <div class="form-group">
            <label>Підтвердження паролю</label>
            <input v-model="passwordConfirm" type="password" required minlength="8" />
          </div>
          <button type="submit" class="btn-submit">Зареєструватися</button>
          <p class="error" v-if="error">{{ error }}</p>
        </form>
        <p>Вже є акаунт? <router-link to="/login">Увійти</router-link></p>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'Register',
  data() {
    return {
      username: '',
      email: '',
      password: '',
      passwordConfirm: '',
      error: ''
    }
  },
  methods: {
    async handleRegister() {
      if (this.password !== this.passwordConfirm) {
        this.error = 'Паролі не співпадають'
        return
      }
      try {
        await this.$store.dispatch('register', {
          username: this.username,
          email: this.email,
          password: this.password,
          password_confirm: this.passwordConfirm
        })
        this.$router.push('/')
      } catch (error) {
        this.error = 'Помилка реєстрації'
      }
    }
  }
}
</script>

<style scoped>
.register {
  padding: 2rem 0;
}

.container {
  max-width: 400px;
  margin: 0 auto;
  padding: 0 2rem;
}

.register-form {
  background: white;
  padding: 2rem;
  border-radius: 8px;
  box-shadow: 0 2px 4px rgba(0,0,0,0.1);
}

.register-form h2 {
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






