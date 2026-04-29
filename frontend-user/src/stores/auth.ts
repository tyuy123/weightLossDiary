import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import api from '../api'

interface User {
  id: number
  username: string
  email: string
  is_active: boolean
  is_admin: boolean
  created_at: string
  profile?: {
    id: number
    user_id: number
    nickname?: string
    avatar?: string
    height?: number
    target_weight?: number
    daily_calorie_budget: number
    daily_water_goal: number
  }
}

export const useAuthStore = defineStore('auth', () => {
  const token = ref<string | null>(localStorage.getItem('token'))
  const user = ref<User | null>(null)
  const loading = ref(false)
  const error = ref('')

  const isAuthenticated = computed(() => !!token.value)

  const setToken = (newToken: string) => {
    token.value = newToken
    localStorage.setItem('token', newToken)
  }

  const clearToken = () => {
    token.value = null
    user.value = null
    localStorage.removeItem('token')
  }

  const login = async (username: string, password: string) => {
    loading.value = true
    error.value = ''
    try {
      const response = await api.post('/api/auth/login', new URLSearchParams({
        username,
        password
      }))
      const { access_token } = response.data
      setToken(access_token)
      await fetchUserInfo()
      return { success: true }
    } catch (err: any) {
      return {
        success: false,
        message: err.response?.data?.detail || '登录失败'
      }
    } finally {
      loading.value = false
    }
  }

  const register = async (username: string, email: string, password: string) => {
    loading.value = true
    error.value = ''
    try {
      const response = await api.post('/api/auth/register', {
        username,
        email,
        password
      })
      const { access_token } = response.data
      setToken(access_token)
      await fetchUserInfo()
      return { success: true }
    } catch (err: any) {
      return {
        success: false,
        message: err.response?.data?.detail || '注册失败'
      }
    } finally {
      loading.value = false
    }
  }

  const logout = () => {
    clearToken()
  }

  const fetchUserInfo = async () => {
    if (!token.value) return
    try {
      const response = await api.get('/api/auth/me')
      user.value = response.data
    } catch (err) {
      clearToken()
    }
  }

  return {
    token,
    user,
    loading,
    error,
    isAuthenticated,
    login,
    register,
    logout,
    fetchUserInfo
  }
})
