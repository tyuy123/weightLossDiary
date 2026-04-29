<script setup lang="ts">
import { ref, computed } from 'vue'

interface DietRecord {
  id: number
  name: string
  calories: number
  time: string
}

const dietRecords = ref<DietRecord[]>([
  { id: 1, name: '早餐', calories: 450, time: '08:00' },
  { id: 2, name: '午餐', calories: 1000, time: '12:30' }
])

const totalCaloriesBudget = ref(2000)

const consumedCalories = computed(() => {
  return dietRecords.value.reduce((sum, record) => sum + record.calories, 0)
})

const remainingCalories = computed(() => {
  return totalCaloriesBudget.value - consumedCalories.value
})

const progressPercentage = computed(() => {
  return Math.min((consumedCalories.value / totalCaloriesBudget.value) * 100, 100)
})

const formatNumber = (num: number): string => {
  return num.toLocaleString()
}
</script>

<template>
  <div class="calorie-card">
    <div class="card-header">
      <span class="card-title">热量预算</span>
    </div>
    
    <div class="card-body">
      <div class="progress-container">
        <svg class="progress-ring" viewBox="0 0 180 180">
          <circle class="progress-ring-bg" cx="90" cy="90" r="75" />
          <circle 
            class="progress-ring-progress" 
            cx="90" 
            cy="90" 
            r="75"
            :stroke-dasharray="471.24"
            :stroke-dashoffset="471.24 * (1 - progressPercentage / 100)"
          />
        </svg>
        
        <div class="progress-content">
          <div class="progress-left">
            <span class="progress-value">{{ formatNumber(consumedCalories) }}<span class="progress-unit"> kcal</span></span>
            <span class="progress-label">今日已摄入</span>
          </div>
          <div class="progress-divider"></div>
          <div class="progress-right">
            <span class="progress-value">{{ formatNumber(remainingCalories) }}<span class="progress-unit"> kcal</span></span>
            <span class="progress-label">剩余预算</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.calorie-card {
  background: linear-gradient(135deg, #e0f0ff 0%, #b3d9ff 100%);
  border-radius: 20px;
  padding: 20px;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.08);
}

.card-header {
  text-align: center;
  margin-bottom: 20px;
}

.card-title {
  font-size: 15px;
  font-weight: 500;
  color: #333;
}

.card-body {
  display: flex;
  justify-content: center;
  align-items: center;
}

.progress-container {
  position: relative;
  width: 180px;
  height: 180px;
}

.progress-ring {
  transform: rotate(-90deg);
  width: 100%;
  height: 100%;
}

.progress-ring-bg {
  fill: none;
  stroke: rgba(255, 255, 255, 0.5);
  stroke-width: 12;
}

.progress-ring-progress {
  fill: none;
  stroke: #4a90e2;
  stroke-width: 12;
  stroke-linecap: round;
  transition: stroke-dashoffset 0.5s ease;
}

.progress-content {
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  display: flex;
  align-items: center;
  gap: 0;
  width: 160px;
}

.progress-left,
.progress-right {
  display: flex;
  flex-direction: column;
  align-items: center;
  text-align: center;
  flex: 1;
}

.progress-divider {
  width: 1px;
  height: 50px;
  background-color: rgba(255, 255, 255, 0.6);
}

.progress-value {
  font-size: 24px;
  font-weight: 600;
  color: #333;
  margin-bottom: 4px;
}

.progress-unit {
  font-size: 12px;
  font-weight: 400;
}

.progress-label {
  font-size: 12px;
  color: #666;
}
</style>
