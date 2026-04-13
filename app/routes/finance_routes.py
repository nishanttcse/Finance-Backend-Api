from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app import models, schemas
from app.schemas import RecordCreate, RecordResponse

router = APIRouter(prefix="/records")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()



@router.post("/", response_model=RecordResponse, tags=["Finance"])
def create_record(
    record: RecordCreate,
    db: Session = Depends(get_db)
):
    new_record = models.FinancialRecord(**record.dict(), user_id=1)

    db.add(new_record)
    db.commit()
    db.refresh(new_record)

    return new_record

@router.get("/", response_model=list[RecordResponse], tags=["Finance"])
def get_records(db: Session = Depends(get_db)):
    return db.query(models.FinancialRecord).all()

@router.put("/{id}", response_model=RecordResponse)
def update_record(
    id: int,
    record: RecordCreate,
    db: Session = Depends(get_db)
):
    db_record = db.query(models.FinancialRecord).filter_by(id=id).first()

    if not db_record:
        raise HTTPException(status_code=404, detail="Record not found")

    for key, value in record.dict().items():
        setattr(db_record, key, value)

    db.commit()
    db.refresh(db_record)

    return db_record

@router.delete("/{id}")
def delete_record(id: int, db: Session = Depends(get_db)):
    record = db.query(models.FinancialRecord).filter_by(id=id).first()

    if not record:
        raise HTTPException(status_code=404, detail="Record not found")

    db.delete(record)
    db.commit()

    return {"message": "Deleted successfully"}