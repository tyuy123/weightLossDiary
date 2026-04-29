<script setup lang="ts">
import { ref } from 'vue'

const isMenuOpen = ref(false)

const toggleMenu = () => {
  isMenuOpen.value = !isMenuOpen.value
}

const recordDiet = () => {
  alert('跳转到记录饮食页面')
  isMenuOpen.value = false
}

const recordWeight = () => {
  alert('跳转到记录体重页面')
  isMenuOpen.value = false
}
</script>

<template>
  <div class="quick-record">
    <div class="menu-options" :class="{ 'menu-open': isMenuOpen }">
      <div class="menu-item" @click="recordWeight">
        <div class="menu-bubble">
          <span class="menu-text">记录<br>体重</span>
        </div>
        <div class="menu-dot"></div>
      </div>
      <div class="menu-item" @click="recordDiet">
        <div class="menu-bubble">
          <span class="menu-text">记录<br>饮食</span>
        </div>
        <div class="menu-dot"></div>
      </div>
    </div>

    <div class="action-buttons">
      <button class="action-btn action-btn-secondary" @click="toggleMenu">
        <svg viewBox="0 0 24 24" class="check-icon">
          <path d="M5 12.5l5 5L19 7" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/>
        </svg>
      </button>
      <button class="action-btn action-btn-primary" @click="toggleMenu">
        <span class="plus-icon">{{ isMenuOpen ? '✕' : '+' }}</span>
      </button>
    </div>
  </div>
</template>

<style scoped>
.quick-record {
  position: fixed;
  right: 20px;
  bottom: 120px;
  z-index: 100;
  display: flex;
  flex-direction: column;
  align-items: flex-end;
  gap: 12px;
}

.menu-options {
  display: flex;
  flex-direction: column;
  gap: 8px;
  opacity: 0;
  transform: translateY(20px);
  transition: all 0.3s ease;
  pointer-events: none;
}

.menu-options.menu-open {
  opacity: 1;
  transform: translateY(0);
  pointer-events: auto;
}

.menu-item {
  display: flex;
  align-items: center;
  gap: 12px;
  cursor: pointer;
}

.menu-bubble {
  background-color: #ffffff;
  border-radius: 50%;
  width: 60px;
  height: 60px;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.15);
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.menu-bubble:hover {
  transform: scale(1.05);
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
}

.menu-text {
  font-size: 12px;
  color: #333;
  text-align: center;
  line-height: 1.3;
}

.menu-dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background-color: #ffffff;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.2);
}

.action-buttons {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.action-btn {
  width: 50px;
  height: 50px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: all 0.2s ease;
  border: none;
}

.action-btn:hover {
  transform: scale(1.05);
}

.action-btn-primary {
  background: linear-gradient(135deg, #ff8c42 0%, #ff6b35 100%);
  box-shadow: 0 4px 15px rgba(255, 107, 53, 0.4);
}

.action-btn-secondary {
  background: linear-gradient(135deg, #ff8c42 0%, #ff6b35 100%);
  box-shadow: 0 4px 15px rgba(255, 107, 53, 0.4);
}

.plus-icon {
  font-size: 28px;
  font-weight: 300;
  color: #ffffff;
  line-height: 1;
}

.check-icon {
  width: 24px;
  height: 24px;
  color: #ffffff;
}
</style>
