from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List, Optional
from datetime import date, datetime
from app.database import get_db
from app.models import User, WeightRecord
from app.schemas import WeightRecordCreate, WeightRecordUpdate, WeightRecordResponse
from app.utils import get_current_user

router = APIRouter()


@router.post("/", response_model=WeightRecordResponse, status_code=status.HTTP_201_CREATED)
def create_weight_record(
    record_data: WeightRecordCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    new_record = WeightRecord(
        user_id=current_user.id,
        weight=record_data.weight,
        body_fat=record_data.body_fat,
        muscle_mass=record_data.muscle_mass,
        record_date=record_data.record_date or datetime.utcnow(),
        note=record_data.note
    )
    db.add(new_record)
    db.commit()
    db.refresh(new_record)
    return new_record


@router.get("/", response_model=List[WeightRecordResponse])
def get_weight_records(
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=200),
    start_date: Optional[date] = None,
    end_date: Optional[date] = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    query = db.query(WeightRecord).filter(WeightRecord.user_id == current_user.id)

    if start_date:
        query = query.filter(func.date(WeightRecord.record_date) >= start_date)
    if end_date:
        query = query.filter(func.date(WeightRecord.record_date) <= end_date)

    records = query.order_by(WeightRecord.record_date.desc()).offset(skip).limit(limit).all()
    return records


@router.get("/latest", response_model=WeightRecordResponse)
def get_latest_weight_record(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    record = db.query(WeightRecord).filter(
        WeightRecord.user_id == current_user.id
    ).order_by(WeightRecord.record_date.desc()).first()
    if not record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="暂无体重记录"
        )
    return record


@router.get("/{record_id}", response_model=WeightRecordResponse)
def get_weight_record(
    record_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    record = db.query(WeightRecord).filter(
        WeightRecord.id == record_id,
        WeightRecord.user_id == current_user.id
    ).first()
    if not record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="记录不存在"
        )
    return record


@router.put("/{record_id}", response_model=WeightRecordResponse)
def update_weight_record(
    record_id: int,
    record_data: WeightRecordUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    record = db.query(WeightRecord).filter(
        WeightRecord.id == record_id,
        WeightRecord.user_id == current_user.id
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
def delete_weight_record(
    record_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    record = db.query(WeightRecord).filter(
        WeightRecord.id == record_id,
        WeightRecord.user_id == current_user.id
    ).first()
    if not record:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="记录不存在"
        )

    db.delete(record)
    db.commit()
    return {"message": "记录删除成功"}
