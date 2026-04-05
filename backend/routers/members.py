from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
import models
import schema

router = APIRouter(prefix="/members", tags=["Members"])


@router.post("/", response_model=schema.Member)
def create_member(member: schema.MemberCreate, db: Session = Depends(get_db)):
    new_member = models.Member(name=member.name)
    db.add(new_member)
    db.commit()
    db.refresh(new_member)
    return new_member


@router.get("/", response_model=list[schema.Member])
def get_members(db: Session = Depends(get_db)):
    return db.query(models.Member).all()


@router.get("/{member_id}", response_model=schema.Member)
def get_member(member_id: int, db: Session = Depends(get_db)):
    member = db.query(models.Member).filter(models.Member.id == member_id).first()
    if not member:
        raise HTTPException(status_code=404, detail="Member not found")
    return member


@router.put("/{member_id}", response_model=schema.Member)
def update_member(member_id: int, data: schema.MemberUpdate, db: Session = Depends(get_db)):
    member = db.query(models.Member).filter(models.Member.id == member_id).first()
    if not member:
        raise HTTPException(status_code=404, detail="Member not found")

    member.name = data.name
    db.commit()
    db.refresh(member)
    return member


@router.delete("/{member_id}")
def delete_member(member_id: int, db: Session = Depends(get_db)):
    member = db.query(models.Member).filter(models.Member.id == member_id).first()
    if not member:
        raise HTTPException(status_code=404, detail="Member not found")

    db.delete(member)
    db.commit()
    return {"message": "Member deleted successfully"}