<script setup lang="ts">
import { ref, onMounted } from 'vue'
import api from '@/api'

const settings = ref({
  apiBaseUrl: 'http://localhost:8000',
  jwtSecret: '',
  databaseUrl: 'sqlite:///./weight_loss.db',
  dailyCalorieBudget: 2000,
  dailyWaterGoal: 2000,
  cupSize: 250
})

const loading = ref(false)
const saving = ref(false)
const saveMessage = ref('')

const fetchSettings = async () => {
  loading.value = true
  try {
  } catch (error) {
    console.error('Failed to fetch settings:', error)
  } finally {
    loading.value = false
  }
}

const saveSettings = async () => {
  saving.value = true
  saveMessage.value = ''
  try {
    await api.post('/api/settings', settings.value)
    saveMessage.value = '设置保存成功'
    setTimeout(() => {
      saveMessage.value = ''
    }, 3000)
  } catch (error) {
    saveMessage.value = '保存失败'
    console.error('Failed to save settings:', error)
  } finally {
    saving.value = false
  }
}

onMounted(() => {
  fetchSettings()
})
</script>

<template>
  <div class="settings-page">
    <div class="section-card">
      <h3 class="section-title">API 配置</h3>
      <div class="settings-grid">
        <div class="setting-item">
          <label class="setting-label">API 基础地址</label>
          <input
            v-model="settings.apiBaseUrl"
            type="text"
            class="setting-input"
            placeholder="http://localhost:8000"
          />
        </div>
        <div class="setting-item">
          <label class="setting-label">JWT 密钥</label>
          <input
            v-model="settings.jwtSecret"
            type="password"
            class="setting-input"
            placeholder="请输入密钥"
          />
        </div>
        <div class="setting-item">
          <label class="setting-label">数据库连接</label>
          <input
            v-model="settings.databaseUrl"
            type="text"
            class="setting-input"
            placeholder="sqlite:///./weight_loss.db"
          />
        </div>
      </div>
    </div>

    <div class="section-card">
      <h3 class="section-title">默认设置</h3>
      <div class="settings-grid">
        <div class="setting-item">
          <label class="setting-label">每日热量预算 (kcal)</label>
          <input
            v-model.number="settings.dailyCalorieBudget"
            type="number"
            class="setting-input"
            min="0"
          />
        </div>
        <div class="setting-item">
          <label class="setting-label">每日饮水目标 (ml)</label>
          <input
            v-model.number="settings.dailyWaterGoal"
            type="number"
            class="setting-input"
            min="0"
          />
        </div>
        <div class="setting-item">
          <label class="setting-label">每杯水容量 (ml)</label>
          <input
            v-model.number="settings.cupSize"
            type="number"
            class="setting-input"
            min="0"
          />
        </div>
      </div>
    </div>

    <div class="section-card">
      <h3 class="section-title">系统信息</h3>
      <div class="system-info-grid">
        <div class="info-row">
          <span class="info-label">系统版本</span>
          <span class="info-value">1.0.0</span>
        </div>
        <div class="info-row">
          <span class="info-label">后端框架</span>
          <span class="info-value">FastAPI</span>
        </div>
        <div class="info-row">
          <span class="info-label">前端框架</span>
          <span class="info-value">Vue 3 + TypeScript</span>
        </div>
        <div class="info-row">
          <span class="info-label">数据库</span>
          <span class="info-value">SQLite (可切换)</span>
        </div>
      </div>
    </div>

    <div class="action-bar">
      <span v-if="saveMessage" class="save-message" :class="{ success: saveMessage === '设置保存成功' }">
        {{ saveMessage }}
      </span>
      <button
        class="save-btn"
        :disabled="saving"
        @click="saveSettings"
      >
        {{ saving ? '保存中...' : '保存设置' }}
      </button>
    </div>
  </div>
</template>

<style scoped>
.settings-page {
  display: flex;
  flex-direction: column;
  gap: 24px;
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
  margin-bottom: 20px;
  padding-bottom: 12px;
  border-bottom: 1px solid #f0f0f0;
}

.settings-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 20px;
}

.setting-item {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.setting-label {
  font-size: 14px;
  font-weight: 500;
  color: #666;
}

.setting-input {
  padding: 12px 16px;
  font-size: 14px;
  border: 1px solid #e0e0e0;
  border-radius: 8px;
  transition: border-color 0.2s;
}

.setting-input:focus {
  outline: none;
  border-color: #3498db;
}

.setting-input:disabled {
  background-color: #f8f9fa;
  cursor: not-allowed;
}

.system-info-grid {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.info-row {
  display: flex;
  align-items: center;
  padding: 12px 0;
  border-bottom: 1px solid #f0f0f0;
}

.info-row:last-child {
  border-bottom: none;
}

.info-label {
  font-size: 14px;
  color: #666;
  min-width: 120px;
}

.info-value {
  font-size: 14px;
  font-weight: 500;
  color: #333;
}

.action-bar {
  display: flex;
  justify-content: flex-end;
  align-items: center;
  gap: 16px;
  padding-top: 8px;
}

.save-message {
  font-size: 14px;
  color: #e74c3c;
}

.save-message.success {
  color: #27ae60;
}

.save-btn {
  padding: 12px 32px;
  font-size: 14px;
  font-weight: 500;
  color: #fff;
  background-color: #3498db;
  border: none;
  border-radius: 8px;
  cursor: pointer;
  transition: all 0.2s;
}

.save-btn:hover:not(:disabled) {
  background-color: #2980b9;
  transform: translateY(-1px);
}

.save-btn:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}
</style>
