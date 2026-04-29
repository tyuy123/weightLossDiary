<script setup lang="ts">
import DateDisplay from '../components/DateDisplay.vue'
import CalorieCard from '../components/CalorieCard.vue'
import QuickRecord from '../components/QuickRecord.vue'
import WaterIntake from '../components/WaterIntake.vue'
import BottomNav from '../components/BottomNav.vue'
import { useAuthStore } from '../stores/auth'

const authStore = useAuthStore()
</script>

<template>
  <div class="home-page">
    <header class="page-header">
      <h1 class="page-title">日记</h1>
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
}

.page-title {
  font-size: 24px;
  font-weight: 600;
  color: #1a1a1a;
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
