<template>
  <div>
    <div class="page-header">
      <h2>Leave Requests</h2>
      <div class="filters">
        <select v-model="statusFilter" @change="fetchLeaves">
          <option value="">All statuses</option>
          <option value="pending">Pending</option>
          <option value="approved">Approved</option>
          <option value="rejected">Rejected</option>
        </select>
      </div>
    </div>

    <div v-if="balance" class="balance-bar">
      <span>Annual: <strong>{{ balance.annual_remaining }}</strong>/{{ balance.annual_total }} days left</span>
      <span>Sick: <strong>{{ balance.sick_remaining }}</strong>/{{ balance.sick_total }} days left</span>
    </div>

    <div v-if="loading" class="empty">Loading…</div>
    <div v-else-if="leaves.length === 0" class="empty">No leave requests found.</div>
    <div v-else class="card-list">
      <div v-for="leave in leaves" :key="leave.id" class="leave-card">
        <div class="leave-header">
          <span class="leave-type">{{ leaveTypeLabel(leave.leave_type) }}</span>
          <span :class="['badge', leave.status]">{{ leave.status }}</span>
        </div>
        <p class="dates">{{ leave.start_date }} → {{ leave.end_date }} ({{ leave.duration_days }} day{{ leave.duration_days > 1 ? 's' : '' }})</p>
        <p class="reason">{{ leave.reason }}</p>

        <div v-if="auth.isManager && leave.status === 'pending'" class="review-actions">
          <button class="btn-approve" @click="review(leave.id, 'approved')">Approve</button>
          <button class="btn-reject" @click="review(leave.id, 'rejected')">Reject</button>
        </div>
        <div v-else-if="leave.status === 'pending'" class="cancel-action">
          <button class="btn-cancel" @click="cancelLeave(leave.id)">Cancel</button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import api from '../api'
import { useAuthStore } from '../stores/auth'

const auth = useAuthStore()
const leaves = ref([])
const balance = ref(null)
const loading = ref(true)
const statusFilter = ref('')

const leaveTypeLabel = (t) => ({ annual: 'Annual', sick: 'Sick', emergency: 'Emergency' }[t] ?? t)

async function fetchLeaves() {
  loading.value = true
  const params = statusFilter.value ? { status: statusFilter.value } : {}
  const { data } = await api.get('/leaves/', { params })
  leaves.value = data
  loading.value = false
}

async function fetchBalance() {
  const { data } = await api.get('/leaves/balance/')
  balance.value = data
}

async function review(id, status) {
  await api.patch(`/leaves/${id}/review/`, { status })
  await fetchLeaves()
}

async function cancelLeave(id) {
  await api.delete(`/leaves/${id}/`)
  await fetchLeaves()
  await fetchBalance()
}

onMounted(async () => {
  await Promise.all([fetchLeaves(), fetchBalance()])
})
</script>

<style scoped>
.page-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 1.25rem; }
h2 { font-size: 1.5rem; }
.filters select { padding: 0.4rem 0.75rem; border: 1px solid #ddd; border-radius: 8px; font-size: 0.9rem; }
.balance-bar { background: #eef2ff; border-radius: 10px; padding: 0.75rem 1rem; margin-bottom: 1.25rem; display: flex; gap: 2rem; font-size: 0.9rem; color: #4f46e5; }
.card-list { display: flex; flex-direction: column; gap: 1rem; }
.leave-card { background: #fff; border-radius: 12px; padding: 1.25rem; box-shadow: 0 2px 8px rgba(0,0,0,0.06); }
.leave-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.5rem; }
.leave-type { font-weight: 600; }
.badge { padding: 0.25rem 0.75rem; border-radius: 999px; font-size: 0.8rem; font-weight: 600; text-transform: capitalize; }
.badge.pending { background: #fef3c7; color: #92400e; }
.badge.approved { background: #d1fae5; color: #065f46; }
.badge.rejected { background: #fee2e2; color: #991b1b; }
.dates { font-size: 0.875rem; color: #666; margin-bottom: 0.4rem; }
.reason { font-size: 0.9rem; color: #444; }
.review-actions, .cancel-action { display: flex; gap: 0.75rem; margin-top: 1rem; }
.btn-approve { background: #10b981; color: #fff; border: none; padding: 0.4rem 1rem; border-radius: 8px; cursor: pointer; font-weight: 600; }
.btn-reject { background: #ef4444; color: #fff; border: none; padding: 0.4rem 1rem; border-radius: 8px; cursor: pointer; font-weight: 600; }
.btn-cancel { background: #f3f4f6; color: #333; border: 1px solid #ddd; padding: 0.4rem 1rem; border-radius: 8px; cursor: pointer; }
.empty { color: #888; padding: 2rem 0; text-align: center; }
</style>
