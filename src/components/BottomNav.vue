<script setup lang="ts">
import { ref } from 'vue'

const activeTab = ref('diary')

interface NavItem {
  id: string
  label: string
  icon: string
}

const navItems: NavItem[] = [
  { id: 'diary', label: '日记', icon: '📄' },
  { id: 'stats', label: '统计', icon: '📊' },
  { id: 'goals', label: '目标', icon: '🎯' },
  { id: 'profile', label: '我的', icon: '👤' }
]

const setActiveTab = (id: string) => {
  activeTab.value = id
}
</script>

<template>
  <nav class="bottom-nav">
    <div class="nav-container">
      <div 
        v-for="item in navItems" 
        :key="item.id"
        class="nav-item"
        :class="{ 'nav-item-active': activeTab === item.id }"
        @click="setActiveTab(item.id)"
      >
        <span class="nav-icon">{{ item.icon }}</span>
        <span class="nav-label">{{ item.label }}</span>
      </div>
    </div>
  </nav>
</template>

<style scoped>
.bottom-nav {
  position: fixed;
  bottom: 0;
  left: 50%;
  transform: translateX(-50%);
  width: 100%;
  max-width: 430px;
  background-color: #ffffff;
  border-top: 1px solid #f0f0f0;
  box-shadow: 0 -2px 10px rgba(0, 0, 0, 0.05);
  z-index: 50;
}

.nav-container {
  display: flex;
  justify-content: space-around;
  align-items: center;
  padding: 8px 0;
  padding-bottom: calc(8px + env(safe-area-inset-bottom));
}

.nav-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 4px;
  cursor: pointer;
  padding: 4px 12px;
  transition: all 0.2s ease;
  border-radius: 8px;
}

.nav-item:hover {
  background-color: #f5f7fa;
}

.nav-icon {
  font-size: 18px;
  opacity: 0.6;
  transition: opacity 0.2s ease;
}

.nav-label {
  font-size: 11px;
  color: #999;
  transition: color 0.2s ease;
}

.nav-item-active .nav-icon {
  opacity: 1;
}

.nav-item-active .nav-label {
  color: #4a90e2;
  font-weight: 500;
}
</style>
