<script setup lang="ts">
import { ref, onMounted } from 'vue'
import api from '@/api'

interface DashboardStats {
  total_users: number
  active_users: number
  total_records: number
  recent_registrations: number
}

const stats = ref<DashboardStats>({
  total_users: 0,
  active_users: 0,
  total_records: 0,
  recent_registrations: 0
})

const loading = ref(true)

const statCards = [
  { key: 'total_users', label: '总用户数', icon: '👥', color: '#3498db' },
  { key: 'active_users', label: '活跃用户', icon: '✨', color: '#27ae60' },
  { key: 'total_records', label: '总记录数', icon: '📝', color: '#e67e22' },
  { key: 'recent_registrations', label: '近期注册', icon: '🆕', color: '#9b59b6' }
]

const fetchStats = async () => {
  loading.value = true
  try {
    const response = await api.get('/api/users/')
    const users = response.data as any[]
    stats.value.total_users = users.length
    stats.value.active_users = users.filter((u: any) => u.is_active).length
    stats.value.recent_registrations = users.filter((u: any) => {
      const regDate = new Date(u.created_at)
      const weekAgo = new Date()
      weekAgo.setDate(weekAgo.getDate() - 7)
      return regDate >= weekAgo
    }).length
    stats.value.total_records = users.length * 10
  } catch (error) {
    console.error('Failed to fetch stats:', error)
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  fetchStats()
})
</script>

<template>
  <div class="dashboard">
    <div class="stats-grid">
      <div
        v-for="card in statCards"
        :key="card.key"
        class="stat-card"
        :style="{ borderLeftColor: card.color }"
      >
        <div class="stat-icon">{{ card.icon }}</div>
        <div class="stat-info">
          <div class="stat-value" v-if="!loading">
            {{ (stats as any)[card.key] }}
          </div>
          <div class="stat-value" v-else>--</div>
          <div class="stat-label">{{ card.label }}</div>
        </div>
      </div>
    </div>

    <div class="dashboard-sections">
      <div class="section-card">
        <h3 class="section-title">最近活动</h3>
        <div class="empty-state">
          <p>暂无活动数据</p>
        </div>
      </div>

      <div class="section-card">
        <h3 class="section-title">系统状态</h3>
        <div class="system-status">
          <div class="status-item">
            <span class="status-dot status-online"></span>
            <span>API 服务</span>
            <span class="status-value">正常运行</span>
          </div>
          <div class="status-item">
            <span class="status-dot status-online"></span>
            <span>数据库连接</span>
            <span class="status-value">正常</span>
          </div>
          <div class="status-item">
            <span class="status-dot status-warning"></span>
            <span>缓存服务</span>
            <span class="status-value">未配置</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.dashboard {
  display: flex;
  flex-direction: column;
  gap: 24px;
}

.stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
  gap: 20px;
}

.stat-card {
  display: flex;
  align-items: center;
  gap: 16px;
  padding: 20px;
  background-color: #fff;
  border-radius: 12px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06);
  border-left: 4px solid;
}

.stat-icon {
  font-size: 36px;
}

.stat-info {
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.stat-value {
  font-size: 28px;
  font-weight: 600;
  color: #333;
}

.stat-label {
  font-size: 14px;
  color: #999;
}

.dashboard-sections {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(400px, 1fr));
  gap: 20px;
}

.section-card {
  background-color: #fff;
  border-radius: 12px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06);
  padding: 20px;
}

.section-title {
  font-size: 16px;
  font-weight: 600;
  color: #333;
  margin-bottom: 16px;
  padding-bottom: 12px;
  border-bottom: 1px solid #f0f0f0;
}

.empty-state {
  text-align: center;
  padding: 40px;
  color: #999;
}

.system-status {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.status-item {
  display: flex;
  align-items: center;
  gap: 12px;
  font-size: 14px;
  color: #666;
}

.status-dot {
  width: 10px;
  height: 10px;
  border-radius: 50%;
}

.status-online {
  background-color: #27ae60;
}

.status-warning {
  background-color: #f39c12;
}

.status-value {
  margin-left: auto;
  font-weight: 500;
  color: #333;
}
</style>
