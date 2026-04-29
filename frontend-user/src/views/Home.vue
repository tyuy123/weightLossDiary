<script setup lang="ts">
import { onMounted } from 'vue'
import { useAuthStore } from '@/stores/auth'
import DateDisplay from '../components/DateDisplay.vue'
import CalorieCard from '../components/CalorieCard.vue'
import QuickRecord from '../components/QuickRecord.vue'
import WaterIntake from '../components/WaterIntake.vue'
import BottomNav from '../components/BottomNav.vue'

const authStore = useAuthStore()

onMounted(async () => {
  if (authStore.isAuthenticated && !authStore.user) {
    await authStore.fetchUserInfo()
  }
})
</script>

<template>
  <div class="home-page">
    <header class="page-header">
      <h1 class="page-title">日记</h1>
      <div class="user-info" v-if="authStore.user">
        <span class="welcome-text">你好，{{ authStore.user.username }}</span>
      </div>
    </header>

    <main class="page-content">
      <DateDisplay />
      <CalorieCard />
      <QuickRecord />
      <WaterIntake />
    </main>

    <BottomNav />
  </div>
</template>

<style scoped>
.home-page {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  background-color: #ffffff;
}

.page-header {
  padding: 20px 20px 10px;
  background-color: #ffffff;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.page-title {
  font-size: 24px;
  font-weight: 600;
  color: #1a1a1a;
}

.user-info {
  display: flex;
  align-items: center;
}

.welcome-text {
  font-size: 14px;
  color: #666;
}

.page-content {
  flex: 1;
  padding: 10px 20px 80px;
  display: flex;
  flex-direction: column;
  gap: 20px;
  overflow-y: auto;
}
</style>
