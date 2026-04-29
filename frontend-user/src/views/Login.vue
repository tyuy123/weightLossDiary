<script setup lang="ts">
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const router = useRouter()
const authStore = useAuthStore()

const form = reactive({
  username: '',
  password: ''
})

const loading = ref(false)
const error = ref('')

const handleLogin = async () => {
  if (!form.username || !form.password) {
    error.value = '请输入用户名和密码'
    return
  }

  loading.value = true
  error.value = ''

  const result = await authStore.login(form.username, form.password)

  loading.value = false

  if (result.success) {
    router.push('/')
  } else {
    error.value = result.message || '登录失败'
  }
}

const goToRegister = () => {
  router.push('/register')
}
</script>

<template>
  <div class="login-page">
    <div class="login-header">
      <div class="logo-section">
        <div class="logo-icon">📝</div>
        <h1 class="app-name">减肥日记</h1>
        <p class="app-slogan">记录每一天，遇见更好的自己</p>
      </div>
    </div>

    <div class="login-content">
      <div class="form-card">
        <h2 class="form-title">登录账户</h2>

        <form class="login-form" @submit.prevent="handleLogin">
          <div class="form-group">
            <label class="form-label">用户名</label>
            <input
              v-model="form.username"
              type="text"
              class="form-input"
              placeholder="请输入用户名"
              autocomplete="username"
            />
          </div>

          <div class="form-group">
            <label class="form-label">密码</label>
            <input
              v-model="form.password"
              type="password"
              class="form-input"
              placeholder="请输入密码"
              autocomplete="current-password"
              @keyup.enter="handleLogin"
            />
          </div>

          <div v-if="error" class="error-message">
            {{ error }}
          </div>

          <button type="submit" class="login-btn" :disabled="loading">
            <span v-if="loading">登录中...</span>
            <span v-else>登 录</span>
          </button>
        </form>

        <div class="divider">
          <span class="divider-text">还没有账号？</span>
        </div>

        <button type="button" class="register-link-btn" @click="goToRegister">
          立即注册
        </button>
      </div>
    </div>

    <div class="login-footer">
      <p class="copyright">© 2024 减肥日记</p>
    </div>
  </div>
</template>

<style scoped>
.login-page {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  background: linear-gradient(180deg, #f8fafc 0%, #ffffff 100%);
}

.login-header {
  padding: 60px 20px 40px;
  text-align: center;
}

.logo-section {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 12px;
}

.logo-icon {
  font-size: 56px;
}

.app-name {
  font-size: 28px;
  font-weight: 700;
  color: #1a1a1a;
}

.app-slogan {
  font-size: 14px;
  color: #999;
}

.login-content {
  flex: 1;
  padding: 0 20px;
}

.form-card {
  background-color: #ffffff;
  border-radius: 20px;
  padding: 28px 24px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.06);
}

.form-title {
  font-size: 20px;
  font-weight: 600;
  color: #1a1a1a;
  margin-bottom: 24px;
  text-align: center;
}

.login-form {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.form-group {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.form-label {
  font-size: 14px;
  font-weight: 500;
  color: #333;
}

.form-input {
  padding: 14px 16px;
  font-size: 15px;
  border: 1px solid #e5e7eb;
  border-radius: 12px;
  background-color: #fafafa;
  transition: all 0.2s ease;
}

.form-input:focus {
  outline: none;
  border-color: #4a90e2;
  background-color: #ffffff;
  box-shadow: 0 0 0 3px rgba(74, 144, 226, 0.1);
}

.form-input::placeholder {
  color: #aaa;
}

.error-message {
  padding: 12px;
  background-color: #fef2f2;
  border: 1px solid #fecaca;
  border-radius: 10px;
  font-size: 13px;
  color: #dc2626;
}

.login-btn {
  margin-top: 8px;
  padding: 15px;
  font-size: 16px;
  font-weight: 600;
  color: #fff;
  background: linear-gradient(135deg, #4a90e2 0%, #357abd 100%);
  border: none;
  border-radius: 12px;
  cursor: pointer;
  transition: all 0.2s ease;
}

.login-btn:hover:not(:disabled) {
  transform: translateY(-1px);
  box-shadow: 0 8px 20px rgba(74, 144, 226, 0.3);
}

.login-btn:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.divider {
  display: flex;
  align-items: center;
  margin: 24px 0;
}

.divider-text {
  font-size: 13px;
  color: #999;
  padding: 0 12px;
}

.divider::before,
.divider::after {
  content: '';
  flex: 1;
  height: 1px;
  background-color: #e5e7eb;
}

.register-link-btn {
  width: 100%;
  padding: 14px;
  font-size: 15px;
  font-weight: 500;
  color: #4a90e2;
  background-color: #f0f7ff;
  border: 1px solid #d0e4ff;
  border-radius: 12px;
  cursor: pointer;
  transition: all 0.2s ease;
}

.register-link-btn:hover {
  background-color: #e1f0ff;
}

.login-footer {
  padding: 24px;
  text-align: center;
}

.copyright {
  font-size: 12px;
  color: #ccc;
}
</style>
