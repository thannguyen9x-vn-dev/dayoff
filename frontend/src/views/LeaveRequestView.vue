<template>
  <div class="form-wrapper">
    <h2>New Leave Request</h2>

    <form @submit.prevent="handleSubmit" class="leave-form">
      <div class="field">
        <label>Leave Type</label>
        <select v-model="form.leave_type" required>
          <option value="">Select type</option>
          <option value="annual">Annual Leave</option>
          <option value="sick">Sick Leave</option>
          <option value="emergency">Emergency Leave</option>
        </select>
      </div>

      <div class="row">
        <div class="field">
          <label>Start Date</label>
          <input v-model="form.start_date" type="date" required />
        </div>
        <div class="field">
          <label>End Date</label>
          <input v-model="form.end_date" type="date" required />
        </div>
      </div>

      <div class="field">
        <label>Reason</label>
        <textarea v-model="form.reason" rows="4" required placeholder="Briefly describe why you need this leave…"></textarea>
      </div>

      <p v-if="error" class="error">{{ error }}</p>
      <p v-if="success" class="success">Leave request submitted!</p>

      <div class="actions">
        <router-link to="/" class="btn-secondary">Cancel</router-link>
        <button type="submit" :disabled="loading">
          {{ loading ? 'Submitting…' : 'Submit Request' }}
        </button>
      </div>
    </form>
  </div>
</template>

<script setup>
import { reactive, ref } from 'vue'
import { useRouter } from 'vue-router'
import api from '../api'

const router = useRouter()
const form = reactive({ leave_type: '', start_date: '', end_date: '', reason: '' })
const error = ref('')
const success = ref(false)
const loading = ref(false)

async function handleSubmit() {
  error.value = ''
  loading.value = true
  try {
    await api.post('/leaves/', form)
    success.value = true
    setTimeout(() => router.push('/'), 1200)
  } catch (e) {
    error.value = e.response?.data?.detail ?? 'Something went wrong. Please try again.'
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.form-wrapper { max-width: 600px; margin: 0 auto; }
h2 { margin-bottom: 1.5rem; font-size: 1.5rem; }
.leave-form { background: #fff; padding: 2rem; border-radius: 12px; box-shadow: 0 2px 8px rgba(0,0,0,0.06); }
.field { margin-bottom: 1.25rem; }
.field label { display: block; margin-bottom: 0.4rem; font-size: 0.875rem; font-weight: 600; color: #555; }
.field input, .field select, .field textarea { width: 100%; padding: 0.6rem 0.8rem; border: 1px solid #ddd; border-radius: 8px; font-size: 1rem; font-family: inherit; }
.field input:focus, .field select:focus, .field textarea:focus { outline: none; border-color: #4f46e5; }
.row { display: grid; grid-template-columns: 1fr 1fr; gap: 1rem; }
.actions { display: flex; justify-content: flex-end; gap: 1rem; margin-top: 1.5rem; }
.btn-secondary { padding: 0.6rem 1.25rem; border: 1px solid #ddd; border-radius: 8px; text-decoration: none; color: #555; font-size: 1rem; display: inline-flex; align-items: center; }
button { padding: 0.6rem 1.5rem; background: #4f46e5; color: #fff; border: none; border-radius: 8px; font-size: 1rem; cursor: pointer; font-weight: 600; }
button:disabled { opacity: 0.6; cursor: not-allowed; }
.error { color: #dc2626; font-size: 0.875rem; margin-bottom: 1rem; }
.success { color: #059669; font-size: 0.875rem; margin-bottom: 1rem; font-weight: 600; }
</style>
