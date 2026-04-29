from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List, Optional
from datetime import date, datetime
from app.database import get_db
from app.models import User, WaterRecord, UserProfile
from app.schemas import WaterRecordCreate, WaterRecordResponse, DailyWaterSummary
from app.utils import get_current_user

router = APIRouter()


@router.post("/", response_model=WaterRecordResponse, status_code=status.HTTP_201_CREATED)
def create_water_record(
    record_data: WaterRecordCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    new_record = WaterRecord(
        user_id=current_user.id,
        amount=record_data.amount or 250,
        record_date=record_data.record_date or datetime.utcnow()
    )
    db.add(new_record)
    db.commit()
    db.refresh(new_record)
    return new_record


@router.get("/", response_model=List[WaterRecordResponse])
def get_water_records(
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=200),
    start_date: Optional[date] = None,
    end_date: Optional[date] = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    query = db.query(WaterRecord).filter(WaterRecord.user_id == current_user.id)

    if start_date:
        query = query.filter(func.date(WaterRecord.record_date) >= start_date)
    if end_date:
        query = query.filter(func.date(WaterRecord.record_date) <= end_date)

    records = query.order_by(WaterRecord.record_date.desc()).offset(skip).limit(limit).all()
    return records


@router.get("/today", response_model=List[WaterRecordResponse])
def get_today_water_records(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    today = datetime.utcnow().date()
    records = db.query(WaterRecord).filter(
        WaterRecord.user_id == current_user.id,
        func.date(WaterRecord.record_date) == today
    ).order_by(WaterRecord.record_date.desc()).all()
    return records


@router.get("/summary/today", response_model=DailyWaterSummary)
def get_today_water_summary(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    today = datetime.utcnow().date()

    result = db.query(
        func.sum(WaterRecord.amount).label("total_ml"),
        func.count(WaterRecord.id).label("cups_count")
    ).filter(
        WaterRecord.user_id == current_user.id,
        func.date(WaterRecord.record_date) == today
    ).first()

    total_ml = result.total_ml or 0
    cups_count = result.cups_count or 0

    profile = db.query(UserProfile).filter(UserProfile.user_id == current_user.id).first()
    goal = profile.daily_water_goal if profile else 2000
    remaining = goal - total_ml

    return DailyWaterSummary(
        date=today.isoformat(),
        total_ml=total_ml,
        goal=goal,
        remaining=remaining,
        cups_count=cups_count
    )


@router.get("/{record_id}", response_model=WaterRecordResponse)
def get_water_record(
    record_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    record = db.query(WaterRecord).filter(
        WaterRecord.id == record_id,
        WaterRecord.user_id == current_user.id
    ).first()
    if not record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="记录不存在"
        )
    return record


@router.delete("/{record_id}")
def delete_water_record(
    record_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    record = db.query(WaterRecord).filter(
        WaterRecord.id == record_id,
        WaterRecord.user_id == current_user.id
    ).first()
    if not record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="记录不存在"
        )

    db.delete(record)
    db.commit()
    return {"message": "记录删除成功"}
