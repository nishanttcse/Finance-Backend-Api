from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app import models
from sqlalchemy import func

router = APIRouter(prefix="/dashboard")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/summary")
def summary(db: Session = Depends(get_db)):
    income = db.query(func.sum(models.FinancialRecord.amount)).filter(
        models.FinancialRecord.type == "income"
    ).scalar() or 0

    expense = db.query(func.sum(models.FinancialRecord.amount)).filter(
        models.FinancialRecord.type == "expense"
    ).scalar() or 0

    return {
        "total_income": income,
        "total_expense": expense,
        "net_balance": income - expense
    }
@router.get("/category")
def category_summary(db: Session = Depends(get_db)):
    data = db.query(
        models.FinancialRecord.category,
        func.sum(models.FinancialRecord.amount)
    ).group_by(models.FinancialRecord.category).all()

    return [{"category": c, "total": t} for c, t in data]

@router.get("/monthly")
def monthly_summary(db: Session = Depends(get_db)):
    data = db.query(
        func.strftime("%Y-%m", models.FinancialRecord.date),
        func.sum(models.FinancialRecord.amount)
    ).group_by(func.strftime("%Y-%m", models.FinancialRecord.date)).all()

    return [{"month": m, "total": t} for m, t in data]