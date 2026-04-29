from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List, Optional
from datetime import date, datetime
from app.database import get_db
from app.models import User, DietRecord, UserProfile
from app.schemas import (
    DietRecordCreate, DietRecordUpdate, DietRecordResponse, DailyCalorieSummary
)
from app.utils import get_current_user

router = APIRouter()


@router.post("/", response_model=DietRecordResponse, status_code=status.HTTP_201_CREATED)
def create_diet_record(
    record_data: DietRecordCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    new_record = DietRecord(
        user_id=current_user.id,
        meal_type=record_data.meal_type,
        food_name=record_data.food_name,
        calories=record_data.calories,
        protein=record_data.protein,
        carbs=record_data.carbs,
        fat=record_data.fat,
        record_date=record_data.record_date or datetime.utcnow()
    )
    db.add(new_record)
    db.commit()
    db.refresh(new_record)
    return new_record


@router.get("/", response_model=List[DietRecordResponse])
def get_diet_records(
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=200),
    meal_type: Optional[str] = None,
    start_date: Optional[date] = None,
    end_date: Optional[date] = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    query = db.query(DietRecord).filter(DietRecord.user_id == current_user.id)

    if meal_type:
        query = query.filter(DietRecord.meal_type == meal_type)
    if start_date:
        query = query.filter(func.date(DietRecord.record_date) >= start_date)
    if end_date:
        query = query.filter(func.date(DietRecord.record_date) <= end_date)

    records = query.order_by(DietRecord.record_date.desc()).offset(skip).limit(limit).all()
    return records


@router.get("/today", response_model=List[DietRecordResponse])
def get_today_diet_records(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    today = datetime.utcnow().date()
    records = db.query(DietRecord).filter(
        DietRecord.user_id == current_user.id,
        func.date(DietRecord.record_date) == today
    ).order_by(DietRecord.record_date.desc()).all()
    return records


@router.get("/summary/today", response_model=DailyCalorieSummary)
def get_today_calorie_summary(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    today = datetime.utcnow().date()

    result = db.query(
        func.sum(DietRecord.calories).label("total_calories"),
        func.count(DietRecord.id).label("records_count")
    ).filter(
        DietRecord.user_id == current_user.id,
        func.date(DietRecord.record_date) == today
    ).first()

    total_calories = result.total_calories or 0
    records_count = result.records_count or 0

    profile = db.query(UserProfile).filter(UserProfile.user_id == current_user.id).first()
    budget = profile.daily_calorie_budget if profile else 2000
    remaining = budget - total_calories

    return DailyCalorieSummary(
        date=today.isoformat(),
        total_calories=total_calories,
        budget=budget,
        remaining=remaining,
        records_count=records_count
    )


@router.get("/{record_id}", response_model=DietRecordResponse)
def get_diet_record(
    record_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    record = db.query(DietRecord).filter(
        DietRecord.id == record_id,
        DietRecord.user_id == current_user.id
    ).first()
    if not record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="记录不存在"
        )
    return record


@router.put("/{record_id}", response_model=DietRecordResponse)
def update_diet_record(
    record_id: int,
    record_data: DietRecordUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    record = db.query(DietRecord).filter(
        DietRecord.id == record_id,
        DietRecord.user_id == current_user.id
    ).first()
    if not record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="记录不存在"
        )

    for key, value in record_data.model_dump(exclude_unset=True).items():
        setattr(record, key, value)

    record.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(record)
    return record


@router.delete("/{record_id}")
def delete_diet_record(
    record_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    record = db.query(DietRecord).filter(
        DietRecord.id == record_id,
        DietRecord.user_id == current_user.id
    ).first()
    if not record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="记录不存在"
        )

    db.delete(record)
    db.commit()
    return {"message": "记录删除成功"}
