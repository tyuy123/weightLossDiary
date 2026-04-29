<script setup lang="ts">
import { RouterView, useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import { ref } from 'vue'

const authStore = useAuthStore()
const router = useRouter()

const sidebarOpen = ref(true)
const activeMenu = ref('dashboard')

const menuItems = [
  { id: 'dashboard', label: '仪表盘', icon: '📊', path: '/' },
  { id: 'users', label: '用户管理', icon: '👥', path: '/users' },
  { id: 'statistics', label: '数据统计', icon: '📈', path: '/statistics' },
  { id: 'settings', label: '系统设置', icon: '⚙️', path: '/settings' }
]

const handleMenuClick = (item: typeof menuItems[0]) => {
  activeMenu.value = item.id
  router.push(item.path)
}

const handleLogout = () => {
  authStore.logout()
  router.push('/login')
}
</script>

<template>
  <div class="layout">
    <aside class="sidebar" :class="{ 'sidebar-collapsed': !sidebarOpen }">
      <div class="sidebar-header">
        <h1 class="logo">减肥日记</h1>
        <button class="toggle-btn" @click="sidebarOpen = !sidebarOpen">
          {{ sidebarOpen ? '◀' : '▶' }}
        </button>
      </div>

      <nav class="sidebar-nav">
        <button
          v-for="item in menuItems"
          :key="item.id"
          class="nav-item"
          :class="{ 'nav-item-active': activeMenu === item.id }"
          @click="handleMenuClick(item)"
        >
          <span class="nav-icon">{{ item.icon }}</span>
          <span class="nav-label" v-if="sidebarOpen">{{ item.label }}</span>
        </button>
      </nav>

      <div class="sidebar-footer">
        <button class="logout-btn" @click="handleLogout">
          <span class="logout-icon">🚪</span>
          <span class="logout-label" v-if="sidebarOpen">退出登录</span>
        </button>
      </div>
    </aside>

    <div class="main">
      <header class="header">
        <div class="header-left">
          <h2 class="page-title">{{ menuItems.find(m => m.id === activeMenu)?.label || '仪表盘' }}</h2>
        </div>
        <div class="header-right">
          <div class="user-info">
            <span class="user-name">{{ authStore.user?.username || '管理员' }}</span>
            <span class="user-badge" v-if="authStore.user?.is_admin">管理员</span>
          </div>
        </div>
      </header>

      <main class="content">
        <RouterView />
      </main>
    </div>
  </div>
</template>

<style scoped>
.layout {
  display: flex;
  min-height: 100vh;
  background-color: #f5f7fa;
}

.sidebar {
  width: 240px;
  background-color: #2c3e50;
  color: #fff;
  display: flex;
  flex-direction: column;
  transition: width 0.3s ease;
}

.sidebar-collapsed {
  width: 70px;
}

.sidebar-header {
  padding: 20px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  border-bottom: 1px solid rgba(255, 255, 255, 0.1);
}

.logo {
  font-size: 18px;
  font-weight: 600;
  white-space: nowrap;
}

.sidebar-collapsed .logo {
  display: none;
}

.toggle-btn {
  background: none;
  border: none;
  color: #fff;
  font-size: 16px;
  cursor: pointer;
  padding: 4px 8px;
  border-radius: 4px;
  transition: background-color 0.2s;
}

.toggle-btn:hover {
  background-color: rgba(255, 255, 255, 0.1);
}

.sidebar-nav {
  flex: 1;
  padding: 20px 10px;
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.nav-item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 12px 15px;
  border-radius: 8px;
  cursor: pointer;
  transition: all 0.2s;
  background: none;
  border: none;
  color: #bdc3c7;
  text-align: left;
}

.nav-item:hover {
  background-color: rgba(255, 255, 255, 0.1);
  color: #fff;
}

.nav-item-active {
  background-color: #3498db;
  color: #fff;
}

.sidebar-collapsed .nav-item {
  justify-content: center;
  padding: 12px;
}

.nav-icon {
  font-size: 18px;
}

.sidebar-footer {
  padding: 20px 10px;
  border-top: 1px solid rgba(255, 255, 255, 0.1);
}

.logout-btn {
  display: flex;
  align-items: center;
  gap: 12px;
  width: 100%;
  padding: 12px 15px;
  border-radius: 8px;
  cursor: pointer;
  transition: all 0.2s;
  background: none;
  border: none;
  color: #e74c3c;
  text-align: left;
}

.logout-btn:hover {
  background-color: rgba(231, 76, 60, 0.1);
}

.sidebar-collapsed .logout-btn {
  justify-content: center;
  padding: 12px;
}

.main {
  flex: 1;
  display: flex;
  flex-direction: column;
  min-width: 0;
}

.header {
  background-color: #fff;
  padding: 16px 24px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  border-bottom: 1px solid #e0e0e0;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.02);
}

.page-title {
  font-size: 20px;
  font-weight: 600;
  color: #333;
}

.user-info {
  display: flex;
  align-items: center;
  gap: 12px;
}

.user-name {
  font-size: 14px;
  color: #333;
}

.user-badge {
  font-size: 12px;
  padding: 4px 8px;
  background-color: #3498db;
  color: #fff;
  border-radius: 4px;
}

.content {
  flex: 1;
  padding: 24px;
  overflow-y: auto;
}
</style>
