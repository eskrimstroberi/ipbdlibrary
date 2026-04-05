from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
import models
import schema

router = APIRouter(prefix="/borrowings", tags=["Borrowings"])


@router.post("/", response_model=schema.Borrowing)
def create_borrowing(data: schema.BorrowingCreate, db: Session = Depends(get_db)):
    member = db.query(models.Member).filter(models.Member.id == data.member_id).first()
    if not member:
        raise HTTPException(status_code=404, detail="Member not found")

    book = db.query(models.Book).filter(models.Book.id == data.book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")

    new_borrowing = models.Borrowing(**data.model_dump())
    db.add(new_borrowing)
    db.commit()
    db.refresh(new_borrowing)
    return new_borrowing


@router.get("/", response_model=list[schema.Borrowing])
def get_borrowings(db: Session = Depends(get_db)):
    return db.query(models.Borrowing).all()


@router.get("/{borrowing_id}", response_model=schema.Borrowing)
def get_borrowing(borrowing_id: int, db: Session = Depends(get_db)):
    borrowing = db.query(models.Borrowing).filter(models.Borrowing.id == borrowing_id).first()
    if not borrowing:
        raise HTTPException(status_code=404, detail="Borrowing not found")
    return borrowing


@router.put("/{borrowing_id}", response_model=schema.Borrowing)
def update_borrowing(borrowing_id: int, data: schema.BorrowingUpdate, db: Session = Depends(get_db)):
    borrowing = db.query(models.Borrowing).filter(models.Borrowing.id == borrowing_id).first()
    if not borrowing:
        raise HTTPException(status_code=404, detail="Borrowing not found")

    member = db.query(models.Member).filter(models.Member.id == data.member_id).first()
    if not member:
        raise HTTPException(status_code=404, detail="Member not found")

    book = db.query(models.Book).filter(models.Book.id == data.book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")

    borrowing.member_id = data.member_id
    borrowing.book_id = data.book_id
    borrowing.borrowed_date = data.borrowed_date
    borrowing.returned_date = data.returned_date

    db.commit()
    db.refresh(borrowing)
    return borrowing


@router.delete("/{borrowing_id}")
def delete_borrowing(borrowing_id: int, db: Session = Depends(get_db)):
    borrowing = db.query(models.Borrowing).filter(models.Borrowing.id == borrowing_id).first()
    if not borrowing:
        raise HTTPException(status_code=404, detail="Borrowing not found")

    db.delete(borrowing)
    db.commit()
    return {"message": "Borrowing deleted successfully"}