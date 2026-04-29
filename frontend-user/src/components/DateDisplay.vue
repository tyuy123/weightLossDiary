<script setup lang="ts">
import { ref, onMounted } from 'vue'

const displayDate = ref('')
const displayWeekday = ref('')

const weekdays = ['星期日', '星期一', '星期二', '星期三', '星期四', '星期五', '星期六']

const formatDate = (date: Date): string => {
  const year = date.getFullYear()
  const month = date.getMonth() + 1
  const day = date.getDate()
  return `${year}年${month}月${day}日`
}

onMounted(() => {
  const now = new Date()
  displayDate.value = formatDate(now)
  displayWeekday.value = weekdays[now.getDay()]
})
</script>

<template>
  <div class="date-display">
    <span class="date-text">{{ displayDate }} {{ displayWeekday }}</span>
  </div>
</template>

<style scoped>
.date-display {
  background-color: #ffffff;
  border-radius: 12px;
  padding: 12px 20px;
  text-align: center;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
  border: 1px solid #f0f0f0;
}

.date-text {
  font-size: 16px;
  font-weight: 500;
  color: #333;
}
</style>
