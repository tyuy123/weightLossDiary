<script setup lang="ts">
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const router = useRouter()
const authStore = useAuthStore()

const form = reactive({
  username: '',
  email: '',
  password: '',
  confirmPassword: ''
})

const loading = ref(false)
const error = ref('')
const success = ref('')

const validateForm = (): boolean => {
  if (!form.username || !form.email || !form.password || !form.confirmPassword) {
    error.value = '请填写所有必填项'
    return false
  }

  if (form.username.length < 3) {
    error.value = '用户名至少需要3个字符'
    return false
  }

  const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/
  if (!emailRegex.test(form.email)) {
    error.value = '请输入有效的邮箱地址'
    return false
  }

  if (form.password.length < 6) {
    error.value = '密码至少需要6个字符'
    return false
  }

  if (form.password !== form.confirmPassword) {
    error.value = '两次输入的密码不一致'
    return false
  }

  return true
}

const handleRegister = async () => {
  error.value = ''
  success.value = ''

  if (!validateForm()) {
    return
  }

  loading.value = true

  const result = await authStore.register({
    username: form.username,
    email: form.email,
    password: form.password
  })

  loading.value = false

  if (result.success) {
    success.value = '注册成功！即将跳转到登录页面...'
    setTimeout(() => {
      router.push('/login')
    }, 1500)
  } else {
    error.value = result.message || '注册失败'
  }
}

const goToLogin = () => {
  router.push('/login')
}
</script>

<template>
  <div class="register-page">
    <div class="register-header">
      <div class="back-btn" @click="goToLogin">
        <span class="back-icon">←</span>
        返回登录
      </div>
    </div>

    <div class="register-content">
      <div class="form-card">
        <h2 class="form-title">创建账户</h2>
        <p class="form-subtitle">开始您的减肥之旅</p>

        <form class="register-form" @submit.prevent="handleRegister">
          <div class="form-group">
            <label class="form-label">用户名</label>
            <input
              v-model="form.username"
              type="text"
              class="form-input"
              placeholder="至少3个字符"
              autocomplete="username"
            />
          </div>

          <div class="form-group">
            <label class="form-label">邮箱</label>
            <input
              v-model="form.email"
              type="email"
              class="form-input"
              placeholder="请输入邮箱地址"
              autocomplete="email"
            />
          </div>

          <div class="form-group">
            <label class="form-label">密码</label>
            <input
              v-model="form.password"
              type="password"
              class="form-input"
              placeholder="至少6个字符"
              autocomplete="new-password"
            />
          </div>

          <div class="form-group">
            <label class="form-label">确认密码</label>
            <input
              v-model="form.confirmPassword"
              type="password"
              class="form-input"
              placeholder="再次输入密码"
              autocomplete="new-password"
              @keyup.enter="handleRegister"
            />
          </div>

          <div v-if="error" class="error-message">
            {{ error }}
          </div>

          <div v-if="success" class="success-message">
            {{ success }}
          </div>

          <button type="submit" class="register-btn" :disabled="loading">
            <span v-if="loading">注册中...</span>
            <span v-else>注 册</span>
          </button>
        </form>

        <div class="divider">
          <span class="divider-text">已有账号？</span>
        </div>

        <button type="button" class="login-link-btn" @click="goToLogin">
          立即登录
        </button>
      </div>
    </div>

    <div class="register-footer">
      <p class="agreement-text">
        注册即表示您同意我们的
        <span class="agreement-link">服务条款</span>
        和
        <span class="agreement-link">隐私政策</span>
      </p>
    </div>
  </div>
</template>

<style scoped>
.register-page {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  background: linear-gradient(180deg, #f8fafc 0%, #ffffff 100%);
}

.register-header {
  padding: 16px 20px;
}

.back-btn {
  display: inline-flex;
  align-items: center;
  gap: 4px;
  font-size: 14px;
  color: #666;
  cursor: pointer;
  transition: color 0.2s ease;
}

.back-btn:hover {
  color: #4a90e2;
}

.back-icon {
  font-size: 16px;
}

.register-content {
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
  font-size: 24px;
  font-weight: 700;
  color: #1a1a1a;
  margin-bottom: 4px;
  text-align: center;
}

.form-subtitle {
  font-size: 14px;
  color: #999;
  text-align: center;
  margin-bottom: 28px;
}

.register-form {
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

.success-message {
  padding: 12px;
  background-color: #f0fdf4;
  border: 1px solid #bbf7d0;
  border-radius: 10px;
  font-size: 13px;
  color: #16a34a;
}

.register-btn {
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

.register-btn:hover:not(:disabled) {
  transform: translateY(-1px);
  box-shadow: 0 8px 20px rgba(74, 144, 226, 0.3);
}

.register-btn:disabled {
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

.login-link-btn {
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

.login-link-btn:hover {
  background-color: #e1f0ff;
}

.register-footer {
  padding: 24px 20px;
  text-align: center;
}

.agreement-text {
  font-size: 12px;
  color: #999;
  line-height: 1.6;
}

.agreement-link {
  color: #4a90e2;
  cursor: pointer;
}

.agreement-link:hover {
  text-decoration: underline;
}
</style>
