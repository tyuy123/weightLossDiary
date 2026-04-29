export interface User {
  id: number
  username: string
  email: string
  is_active: boolean
  is_admin: boolean
  created_at: string
  updated_at?: string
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

export interface DietRecord {
  id: number
  user_id: number
  meal_type: string
  food_name: string
  calories: number
  protein?: number
  carbs?: number
  fat?: number
  record_date: string
  created_at: string
  updated_at: string
}

export interface WeightRecord {
  id: number
  user_id: number
  weight: number
  body_fat?: number
  muscle_mass?: number
  record_date: string
  note?: string
  created_at: string
  updated_at: string
}

export interface WaterRecord {
  id: number
  user_id: number
  amount: number
  record_date: string
  created_at: string
}

export interface DashboardStats {
  total_users: number
  active_users: number
  total_records: number
  recent_registrations: number
}
