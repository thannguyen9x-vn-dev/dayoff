<template>
  <div>
    <nav v-if="auth.isAuthenticated" class="navbar">
      <span class="brand">DayOff</span>
      <div class="nav-links">
        <router-link to="/">Dashboard</router-link>
        <router-link to="/request">New Request</router-link>
        <button @click="handleLogout">Logout</button>
      </div>
    </nav>
    <main class="container">
      <router-view />
    </main>
  </div>
</template>

<script setup>
import { useAuthStore } from './stores/auth'
import { useRouter } from 'vue-router'

const auth = useAuthStore()
const router = useRouter()

function handleLogout() {
  auth.logout()
  router.push('/login')
}
</script>

<style>
* { box-sizing: border-box; margin: 0; padding: 0; }
body { font-family: system-ui, sans-serif; background: #f5f5f5; color: #333; }
.navbar { display: flex; justify-content: space-between; align-items: center; padding: 1rem 2rem; background: #fff; border-bottom: 1px solid #e0e0e0; }
.brand { font-weight: 700; font-size: 1.25rem; color: #4f46e5; }
.nav-links { display: flex; gap: 1.5rem; align-items: center; }
.nav-links a { text-decoration: none; color: #555; font-weight: 500; }
.nav-links a.router-link-active { color: #4f46e5; }
.nav-links button { border: none; background: none; cursor: pointer; color: #555; font-size: 1rem; }
.container { max-width: 900px; margin: 2rem auto; padding: 0 1rem; }
</style>
