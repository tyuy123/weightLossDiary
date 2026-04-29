export interface User {
  id: number
  username: string
  email: string
  is_active: boolean
  is_admin: boolean
  created_at: string
  profile?: UserProfile
}

export interface UserProfile {
  id: number
  user_id: number
  nickname?: string
  avatar?: string
  gender?: string
  birthday?: string
  height?: number
  target_weight?: number
  daily_calorie_budget: number
  daily_water_goal: number
}

export interface Token {
  access_token: string
  token_type: string
}

export interface LoginForm {
  username: string
  password: string
}

export interface RegisterForm {
  username: string
  email: string
  password: string
}

export interface ApiResponse<T = unknown> {
  data?: T
  message?: string
  success: boolean
}
