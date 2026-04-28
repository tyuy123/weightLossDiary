<script setup lang="ts">
import { ref, computed } from 'vue'

const cupSize = 250
const waterCups = ref(4)

const totalMl = computed(() => {
  return waterCups.value * cupSize
})

const waterLevel = computed(() => {
  return Math.min(waterCups.value / 8, 1)
})

const addWater = () => {
  if (waterCups.value < 16) {
    waterCups.value++
  }
}

const reduceWater = () => {
  if (waterCups.value > 0) {
    waterCups.value--
  }
}
</script>

<template>
  <div class="water-intake">
    <div class="water-content">
      <div class="water-left">
        <button class="water-btn" @click="reduceWater">
          <span class="btn-text">−</span>
        </button>
        
        <div class="water-cup">
          <svg class="cup-svg" viewBox="0 0 120 120">
            <defs>
              <clipPath id="cup-clip">
                <circle cx="60" cy="60" r="50" />
              </clipPath>
            </defs>
            
            <circle class="cup-bg" cx="60" cy="60" r="50" />
            <circle class="cup-border" cx="60" cy="60" r="50" />
            
            <g clip-path="url(#cup-clip)">
              <g class="water-group" :style="{ transform: `translateY(${(1 - waterLevel) * 100}%)` }">
                <rect class="water-fill" x="-120" y="0" width="360" height="120" />
                <path class="water-wave water-wave-1" d="M0,60 Q15,40 30,60 T60,60 T90,60 T120,60 T150,60 T180,60 T210,60 T240,60 T270,60 T300,60 T330,60 T360,60 T390,60 V120 H0 Z" />
                <path class="water-wave water-wave-2" d="M0,60 Q20,75 40,60 T80,60 T120,60 T160,60 T200,60 T240,60 T280,60 T320,60 T360,60 T400,60 V120 H0 Z" />
              </g>
            </g>
            
            <text class="cup-label" x="60" y="50">水杯</text>
          </svg>
        </div>
        
        <button class="water-btn" @click="addWater">
          <span class="btn-text">+</span>
        </button>
      </div>
      
      <div class="water-info">
        <div class="info-title">今日饮水</div>
        <div class="info-cups">{{ waterCups }} 杯</div>
        <div class="info-ml">{{ totalMl }}ml</div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.water-intake {
  background-color: #ffffff;
  border-radius: 20px;
  padding: 16px;
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.06);
  border: 1px solid #f0f0f0;
}

.water-content {
  display: flex;
  align-items: center;
  gap: 16px;
}

.water-left {
  display: flex;
  align-items: center;
  gap: 8px;
}

.water-btn {
  width: 28px;
  height: 28px;
  border-radius: 50%;
  background-color: #ffffff;
  border: 1px solid #e0e0e0;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: all 0.2s ease;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
}

.water-btn:hover {
  background-color: #f5f5f5;
  transform: scale(1.1);
}

.water-btn:active {
  transform: scale(0.95);
}

.btn-text {
  font-size: 20px;
  font-weight: 300;
  color: #666;
  line-height: 1;
}

.water-cup {
  width: 100px;
  height: 100px;
  border-radius: 50%;
  background: linear-gradient(135deg, #e0f0ff 0%, #b3d9ff 100%);
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1), inset 0 1px 3px rgba(255, 255, 255, 0.5);
  border: 3px solid #ffffff;
}

.cup-svg {
  width: 90px;
  height: 90px;
}

.cup-bg {
  fill: #e8f4ff;
}

.cup-border {
  fill: none;
  stroke: rgba(255, 255, 255, 0.8);
  stroke-width: 2;
}

.water-group {
  transition: transform 0.5s ease;
}

.water-fill {
  fill: #4a90e2;
}

.water-wave {
  fill: #6ab0f3;
  animation: wave 3s linear infinite;
}

.water-wave-2 {
  animation-delay: -1.5s;
  fill: #8bc4f7;
  opacity: 0.7;
}

@keyframes wave {
  0% {
    transform: translateX(0);
  }
  100% {
    transform: translateX(-120px);
  }
}

.cup-label {
  font-size: 11px;
  fill: #666;
  text-anchor: middle;
  font-weight: 500;
}

.water-info {
  flex: 1;
  display: flex;
  flex-direction: column;
}

.info-title {
  font-size: 13px;
  color: #666;
  margin-bottom: 4px;
}

.info-cups {
  font-size: 20px;
  font-weight: 600;
  color: #333;
  margin-bottom: 2px;
}

.info-ml {
  font-size: 12px;
  color: #999;
}
</style>
