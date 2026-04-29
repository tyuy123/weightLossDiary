<script setup lang="ts">
import { ref, onMounted, computed } from 'vue'
import api from '@/api'
import type { User } from '@/types'

const users = ref<User[]>([])
const loading = ref(false)
const searchText = ref('')
const filterStatus = ref<string | null>(null)

const filteredUsers = computed(() => {
  let result = users.value

  if (searchText.value) {
    const search = searchText.value.toLowerCase()
    result = result.filter(
      (user) =>
        user.username.toLowerCase().includes(search) ||
        user.email.toLowerCase().includes(search)
    )
  }

  if (filterStatus.value !== null) {
    result = result.filter((user) => user.is_active === (filterStatus.value === 'active'))
  }

  return result
})

const fetchUsers = async () => {
  loading.value = true
  try {
    const response = await api.get('/api/users/')
    users.value = response.data
  } catch (error) {
    console.error('Failed to fetch users:', error)
  } finally {
    loading.value = false
  }
}

const toggleUserStatus = async (user: User) => {
  try {
    await api.put(`/api/users/${user.id}`, null, {
      params: { is_active: !user.is_active }
    })
    user.is_active = !user.is_active
  } catch (error) {
    console.error('Failed to update user status:', error)
    alert('操作失败')
  }
}

const toggleUserAdmin = async (user: User) => {
  try {
    await api.put(`/api/users/${user.id}`, null, {
      params: { is_admin: !user.is_admin }
    })
    user.is_admin = !user.is_admin
  } catch (error) {
    console.error('Failed to update user admin status:', error)
    alert('操作失败')
  }
}

const resetPassword = async (user: User) => {
  const newPassword = prompt(`请为用户 "${user.username}" 设置新密码：`, '123456')
  if (newPassword) {
    try {
      await api.put(`/api/users/${user.id}/reset-password`, null, {
        params: { new_password: newPassword }
      })
      alert('密码重置成功')
    } catch (error) {
      console.error('Failed to reset password:', error)
      alert('密码重置失败')
    }
  }
}

const formatDate = (dateStr: string) => {
  return new Date(dateStr).toLocaleDateString('zh-CN')
}

onMounted(() => {
  fetchUsers()
})
</script>

<template>
  <div class="users-page">
    <div class="page-header">
      <div class="search-box">
        <input
          v-model="searchText"
          type="text"
          placeholder="搜索用户名或邮箱..."
          class="search-input"
        />
      </div>
      <div class="filter-box">
        <select v-model="filterStatus" class="filter-select">
          <option :value="null">全部状态</option>
          <option value="active">活跃用户</option>
          <option value="inactive">禁用用户</option>
        </select>
        <button class="refresh-btn" @click="fetchUsers">
          🔄 刷新
        </button>
      </div>
    </div>

    <div class="users-table-container">
      <table class="users-table" v-if="!loading">
        <thead>
          <tr>
            <th>ID</th>
            <th>用户名</th>
            <th>邮箱</th>
            <th>状态</th>
            <th>管理员</th>
            <th>注册时间</th>
            <th>操作</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="user in filteredUsers" :key="user.id">
            <td>{{ user.id }}</td>
            <td>{{ user.username }}</td>
            <td>{{ user.email }}</td>
            <td>
              <span
                class="status-badge"
                :class="user.is_active ? 'status-active' : 'status-inactive'"
              >
                {{ user.is_active ? '活跃' : '禁用' }}
              </span>
            </td>
            <td>
              <span
                class="admin-badge"
                :class="user.is_admin ? 'admin-yes' : 'admin-no'"
              >
                {{ user.is_admin ? '是' : '否' }}
              </span>
            </td>
            <td>{{ formatDate(user.created_at) }}</td>
            <td>
              <div class="action-buttons">
                <button
                  class="action-btn action-btn-toggle"
                  @click="toggleUserStatus(user)"
                >
                  {{ user.is_active ? '禁用' : '启用' }}
                </button>
                <button
                  class="action-btn action-btn-admin"
                  @click="toggleUserAdmin(user)"
                >
                  {{ user.is_admin ? '取消管理' : '设为管理' }}
                </button>
                <button
                  class="action-btn action-btn-reset"
                  @click="resetPassword(user)"
                >
                  重置密码
                </button>
              </div>
            </td>
          </tr>
        </tbody>
      </table>

      <div class="loading-state" v-else>
        <p>加载中...</p>
      </div>

      <div class="empty-state" v-if="!loading && filteredUsers.length === 0">
        <p>暂无用户数据</p>
      </div>
    </div>
  </div>
</template>

<style scoped>
.users-page {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.page-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 16px;
}

.search-box {
  flex: 1;
  min-width: 240px;
}

.search-input {
  width: 100%;
  padding: 10px 16px;
  font-size: 14px;
  border: 1px solid #e0e0e0;
  border-radius: 8px;
  transition: border-color 0.2s;
}

.search-input:focus {
  outline: none;
  border-color: #3498db;
}

.filter-box {
  display: flex;
  gap: 12px;
  align-items: center;
}

.filter-select {
  padding: 10px 16px;
  font-size: 14px;
  border: 1px solid #e0e0e0;
  border-radius: 8px;
  background-color: #fff;
  cursor: pointer;
}

.refresh-btn {
  padding: 10px 20px;
  font-size: 14px;
  color: #fff;
  background-color: #3498db;
  border: none;
  border-radius: 8px;
  cursor: pointer;
  transition: background-color 0.2s;
}

.refresh-btn:hover {
  background-color: #2980b9;
}

.users-table-container {
  background-color: #fff;
  border-radius: 12px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06);
  overflow: hidden;
}

.users-table {
  width: 100%;
  border-collapse: collapse;
}

.users-table thead {
  background-color: #f8f9fa;
}

.users-table th {
  padding: 14px 16px;
  text-align: left;
  font-size: 13px;
  font-weight: 600;
  color: #666;
  border-bottom: 1px solid #e0e0e0;
}

.users-table td {
  padding: 14px 16px;
  font-size: 14px;
  color: #333;
  border-bottom: 1px solid #f0f0f0;
}

.users-table tbody tr:hover {
  background-color: #f8f9fa;
}

.status-badge {
  padding: 4px 12px;
  font-size: 12px;
  border-radius: 20px;
}

.status-active {
  background-color: #d1fae5;
  color: #059669;
}

.status-inactive {
  background-color: #fee2e2;
  color: #dc2626;
}

.admin-badge {
  padding: 4px 12px;
  font-size: 12px;
  border-radius: 20px;
}

.admin-yes {
  background-color: #dbeafe;
  color: #2563eb;
}

.admin-no {
  background-color: #f3f4f6;
  color: #6b7280;
}

.action-buttons {
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
}

.action-btn {
  padding: 6px 12px;
  font-size: 12px;
  border: none;
  border-radius: 6px;
  cursor: pointer;
  transition: all 0.2s;
}

.action-btn-toggle {
  background-color: #fef3c7;
  color: #d97706;
}

.action-btn-toggle:hover {
  background-color: #fde68a;
}

.action-btn-admin {
  background-color: #dbeafe;
  color: #2563eb;
}

.action-btn-admin:hover {
  background-color: #bfdbfe;
}

.action-btn-reset {
  background-color: #e0e7ff;
  color: #4f46e5;
}

.action-btn-reset:hover {
  background-color: #c7d2fe;
}

.loading-state,
.empty-state {
  padding: 60px;
  text-align: center;
  color: #999;
}
</style>
