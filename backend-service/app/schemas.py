from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, EmailStr, Field


class UserBase(BaseModel):
    username: str = Field(..., min_length=3, max_length=50)
    email: EmailStr


class UserCreate(UserBase):
    password: str = Field(..., min_length=6)


class UserLogin(BaseModel):
    username: str
    password: str


class UserProfileBase(BaseModel):
    nickname: Optional[str] = None
    avatar: Optional[str] = None
    gender: Optional[str] = None
    birthday: Optional[datetime] = None
    height: Optional[float] = None
    target_weight: Optional[float] = None
    daily_calorie_budget: Optional[int] = 2000
    daily_water_goal: Optional[int] = 2000


class UserProfileUpdate(UserProfileBase):
    pass


class UserProfileResponse(UserProfileBase):
    id: int
    user_id: int

    class Config:
        from_attributes = True


class UserResponse(UserBase):
    id: int
    is_active: bool
    is_admin: bool
    created_at: datetime
    profile: Optional[UserProfileResponse] = None

    class Config:
        from_attributes = True


class UserAdminResponse(UserResponse):
    updated_at: datetime

    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    user_id: Optional[int] = None
    username: Optional[str] = None
    is_admin: bool = False


class DietRecordBase(BaseModel):
    meal_type: str = Field(..., min_length=1, max_length=20)
    food_name: str = Field(..., min_length=1, max_length=100)
    calories: int = Field(..., ge=0)
    protein: Optional[float] = Field(None, ge=0)
    carbs: Optional[float] = Field(None, ge=0)
    fat: Optional[float] = Field(None, ge=0)
    record_date: Optional[datetime] = None


class DietRecordCreate(DietRecordBase):
    pass


class DietRecordUpdate(DietRecordBase):
    pass


class DietRecordResponse(DietRecordBase):
    id: int
    user_id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class WeightRecordBase(BaseModel):
    weight: float = Field(..., ge=0)
    body_fat: Optional[float] = Field(None, ge=0, le=100)
    muscle_mass: Optional[float] = Field(None, ge=0)
    record_date: Optional[datetime] = None
    note: Optional[str] = Field(None, max_length=500)


class WeightRecordCreate(WeightRecordBase):
    pass


class WeightRecordUpdate(WeightRecordBase):
    pass


class WeightRecordResponse(WeightRecordBase):
    id: int
    user_id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class WaterRecordBase(BaseModel):
    amount: int = Field(default=250, ge=0)
    record_date: Optional[datetime] = None


class WaterRecordCreate(WaterRecordBase):
    pass


class WaterRecordResponse(WaterRecordBase):
    id: int
    user_id: int
    created_at: datetime

    class Config:
        from_attributes = True


class DailyCalorieSummary(BaseModel):
    date: str
    total_calories: int
    budget: int
    remaining: int
    records_count: int


class DailyWaterSummary(BaseModel):
    date: str
    total_ml: int
    goal: int
    remaining: int
    cups_count: int
