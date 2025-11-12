from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app import schemas, services, repositories
from app.database import get_db
from typing import List

router = APIRouter(
    prefix="/trilhas",
    tags=["Trilhas"]
)

trilha_repository = repositories.TrilhaRepository()
trilha_service = services.TrilhaService(trilha_repository)

@router.post("/", response_model=schemas.TrilhaRead, status_code=201)
def create_trilha(trilha: schemas.TrilhaCreate, db: Session = Depends(get_db)):
    return trilha_service.create(db, trilha)

@router.get("/", response_model=List[schemas.TrilhaRead])
def read_trilhas(db: Session = Depends(get_db)):
    return trilha_service.get_all(db)

@router.get("/{trilha_id}", response_model=schemas.TrilhaRead)
def read_trilha(trilha_id: int, db: Session = Depends(get_db)):
    return trilha_service.get_by_id(db, trilha_id) 

@router.put("/{trilha_id}", response_model=schemas.TrilhaRead)
def update_trilha(trilha_id: int, trilha: schemas.TrilhaCreate, db: Session = Depends(get_db)):
    return trilha_service.update(db, trilha_id, trilha) 

@router.delete("/{trilha_id}", response_model=schemas.TrilhaRead)
def delete_trilha(trilha_id: int, db: Session = Depends(get_db)):
    return trilha_service.delete(db, trilha_id) 