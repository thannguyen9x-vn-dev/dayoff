import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '../stores/auth'

const routes = [
  { path: '/login', component: () => import('../views/LoginView.vue'), meta: { public: true } },
  { path: '/', component: () => import('../views/DashboardView.vue') },
  { path: '/request', component: () => import('../views/LeaveRequestView.vue') },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

router.beforeEach(async (to) => {
  const auth = useAuthStore()

  if (!auth.isAuthenticated && localStorage.getItem('access_token')) {
    try { await auth.fetchMe() } catch { /* token invalid */ }
  }

  if (!to.meta.public && !auth.isAuthenticated) {
    return '/login'
  }
})

export default router
