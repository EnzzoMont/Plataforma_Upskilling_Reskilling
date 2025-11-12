from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app import schemas, services, repositories
from app.database import get_db
from typing import List

router = APIRouter(
    prefix="/usuarios",
    tags=["Usuários"]
)

usuario_repository = repositories.UsuarioRepository()
usuario_service = services.UsuarioService(usuario_repository)

@router.post("/", response_model=schemas.UsuarioRead, status_code=201)
def create_usuario(usuario: schemas.UsuarioCreate, db: Session = Depends(get_db)):
    return usuario_service.create(db, usuario)

@router.get("/", response_model=List[schemas.UsuarioRead])
def read_usuarios(db: Session = Depends(get_db)):
    return usuario_service.get_all(db)

@router.get("/{usuario_id}", response_model=schemas.UsuarioRead)
def read_usuario(usuario_id: int, db: Session = Depends(get_db)):
    return usuario_service.get_by_id(db, usuario_id) 

@router.put("/{usuario_id}", response_model=schemas.UsuarioRead)
def update_usuario(usuario_id: int, usuario: schemas.UsuarioCreate, db: Session = Depends(get_db)):
    return usuario_service.update(db, usuario_id, usuario) 

@router.delete("/{usuario_id}", response_model=schemas.UsuarioRead)
def delete_usuario(usuario_id: int, db: Session = Depends(get_db)):
    return usuario_service.delete(db, usuario_id) 