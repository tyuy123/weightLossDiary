import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import api from '@/api'
import type { User, RegisterForm } from '@/types'

export const useAuthStore = defineStore('auth', () => {
  const token = ref<string | null>(localStorage.getItem('token'))
  const user = ref<User | null>(null)

  const isAuthenticated = computed(() => !!token.value)

  const setToken = (newToken: string) => {
    token.value = newToken
    localStorage.setItem('token', newToken)
  }

  const clearToken = () => {
    token.value = null
    localStorage.removeItem('token')
  }

  const login = async (username: string, password: string) => {
    try {
      const response = await api.post('/api/auth/login', new URLSearchParams({
        username,
        password
      }))
      const { access_token } = response.data
      setToken(access_token)
      await fetchUserInfo()
      return { success: true, message: '登录成功' }
    } catch (error: any) {
      return {
        success: false,
        message: error.response?.data?.detail || '登录失败，请检查用户名和密码'
      }
    }
  }

  const register = async (formData: RegisterForm) => {
    try {
      await api.post('/api/auth/register', formData)
      return { success: true, message: '注册成功，请登录' }
    } catch (error: any) {
      return {
        success: false,
        message: error.response?.data?.detail || '注册失败，请稍后重试'
      }
    }
  }

  const logout = () => {
    clearToken()
    user.value = null
  }

  const fetchUserInfo = async () => {
    if (!token.value) return
    try {
      const response = await api.get('/api/auth/me')
      user.value = response.data
    } catch {
      clearToken()
    }
  }

  return {
    token,
    user,
    isAuthenticated,
    login,
    register,
    logout,
    fetchUserInfo
  }
})
