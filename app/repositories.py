from sqlalchemy.orm import Session
from app import models, schemas
from datetime import date

class UsuarioRepository:
    
    def get_all(self, db: Session):
        return db.query(models.Usuario).all()

    def get_by_id(self, db: Session, id: int):
        return db.query(models.Usuario).filter(models.Usuario.id == id).first()

    def create(self, db: Session, usuario: schemas.UsuarioCreate):
        db_usuario = models.Usuario(
            nome=usuario.nome,
            email=usuario.email,
            area_atuacao=usuario.area_atuacao,
            nivel_carreira=usuario.nivel_carreira,
            data_cadastro=date.today()
        )
        db.add(db_usuario)
        db.commit()
        db.refresh(db_usuario)
        return db_usuario

    def update(self, db: Session, id: int, usuario: schemas.UsuarioCreate):
        db_usuario = self.get_by_id(db, id)
        if not db_usuario:
            return None
        
        db_usuario.nome = usuario.nome
        db_usuario.email = usuario.email
        db_usuario.area_atuacao = usuario.area_atuacao
        db_usuario.nivel_carreira = usuario.nivel_carreira
        
        db.commit()
        db.refresh(db_usuario)
        return db_usuario

    def delete(self, db: Session, id: int):
        db_usuario = self.get_by_id(db, id)
        if not db_usuario:
            return None
        
        db.delete(db_usuario)
        db.commit()
        return db_usuario

class TrilhaRepository:

    def get_all(self, db: Session):
        return db.query(models.Trilha).all()

    def get_by_id(self, db: Session, id: int):
        return db.query(models.Trilha).filter(models.Trilha.id == id).first()

    def create(self, db: Session, trilha: schemas.TrilhaCreate):
        db_trilha = models.Trilha(**trilha.model_dump())
        db.add(db_trilha)
        db.commit()
        db.refresh(db_trilha)
        return db_trilha

    def update(self, db: Session, id: int, trilha: schemas.TrilhaCreate):
        db_trilha = self.get_by_id(db, id)
        if not db_trilha:
            return None
        
        for var, value in trilha.model_dump(exclude_unset=True).items():
            setattr(db_trilha, var, value)
            
        db.commit()
        db.refresh(db_trilha)
        return db_trilha

    def delete(self, db: Session, id: int):
        db_trilha = self.get_by_id(db, id)
        if not db_trilha:
            return None
        
        db.delete(db_trilha)
        db.commit()
        return db_trilha