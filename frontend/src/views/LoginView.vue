<template>
  <div class="login-wrapper">
    <form class="login-card" @submit.prevent="handleLogin">
      <h1>DayOff</h1>
      <p class="subtitle">Sign in to manage your leave</p>

      <div class="field">
        <label>Username</label>
        <input v-model="form.username" type="text" required autocomplete="username" />
      </div>
      <div class="field">
        <label>Password</label>
        <input v-model="form.password" type="password" required autocomplete="current-password" />
      </div>

      <p v-if="error" class="error">{{ error }}</p>

      <button type="submit" :disabled="loading">
        {{ loading ? 'Signing in…' : 'Sign in' }}
      </button>
    </form>
  </div>
</template>

<script setup>
import { reactive, ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'

const auth = useAuthStore()
const router = useRouter()
const form = reactive({ username: '', password: '' })
const error = ref('')
const loading = ref(false)

async function handleLogin() {
  error.value = ''
  loading.value = true
  try {
    await auth.login(form.username, form.password)
    router.push('/')
  } catch {
    error.value = 'Invalid username or password.'
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.login-wrapper { display: flex; justify-content: center; align-items: center; min-height: 80vh; }
.login-card { background: #fff; padding: 2.5rem; border-radius: 12px; width: 100%; max-width: 400px; box-shadow: 0 4px 20px rgba(0,0,0,0.08); }
h1 { text-align: center; color: #4f46e5; margin-bottom: 0.25rem; }
.subtitle { text-align: center; color: #888; margin-bottom: 2rem; font-size: 0.9rem; }
.field { margin-bottom: 1.25rem; }
.field label { display: block; margin-bottom: 0.4rem; font-size: 0.875rem; font-weight: 600; color: #555; }
.field input { width: 100%; padding: 0.6rem 0.8rem; border: 1px solid #ddd; border-radius: 8px; font-size: 1rem; }
.field input:focus { outline: none; border-color: #4f46e5; }
button { width: 100%; padding: 0.75rem; background: #4f46e5; color: #fff; border: none; border-radius: 8px; font-size: 1rem; cursor: pointer; font-weight: 600; }
button:disabled { opacity: 0.6; cursor: not-allowed; }
.error { color: #dc2626; font-size: 0.875rem; margin-bottom: 1rem; }
</style>
