from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import Optional
from ..database import SessionLocal
from .. import models, schemas

router = APIRouter()

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/researchers", response_model=schemas.ResearcherList)
def get_researchers(
    q: Optional[str] = Query(None, description="Search query"),
    limit: int = Query(10, ge=1, le=100, description="Limit the number of results"),
    offset: int = Query(0, ge=0, description="Offset for pagination"),
    db: Session = Depends(get_db)
):
    query = db.query(models.Researcher)
    
    # Apply search filter if q is provided
    if q:
    query = query.filter(
        (models.Researcher.name.contains(q)) |
        (models.Researcher.contact.contains(q)) |
        (models.Researcher.affiliation.contains(q))
    )

    
    total = query.count()
    researchers = query.offset(offset).limit(limit).all()
    
    return schemas.ResearcherList(
        items=researchers,
        total=total,
        limit=limit,
        offset=offset
    )

@router.get("/researchers/{id}", response_model=schemas.Researcher)
def get_researcher(id: int, db: Session = Depends(get_db)):
    researcher = db.query(models.Researcher).filter(models.Researcher.id == id).first()
    if not researcher:
        raise HTTPException(status_code=404, detail="Researcher not found")
    return researcher

@router.post("/researchers", response_model=schemas.Researcher, status_code=201)
def create_researcher(researcher: schemas.ResearcherCreate, db: Session = Depends(get_db)):
    # Check if email already exists
    existing_researcher = db.query(models.Researcher).filter(models.Researcher.email == researcher.email).first()
    if existing_researcher:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    db_researcher = models.Researcher(**researcher.model_dump())
    db.add(db_researcher)
    db.commit()
    db.refresh(db_researcher)
    return db_researcher

@router.put("/researchers/{id}", response_model=schemas.Researcher)
def update_researcher(id: int, researcher_update: schemas.ResearcherUpdate, db: Session = Depends(get_db)):
    researcher = db.query(models.Researcher).filter(models.Researcher.id == id).first()
    if not researcher:
        raise HTTPException(status_code=404, detail="Researcher not found")
    # Update fields
    update_data = researcher_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(researcher, field, value)
    
    db.commit()
    db.refresh(researcher)
    return researcher