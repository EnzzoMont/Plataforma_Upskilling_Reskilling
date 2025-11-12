from sqlalchemy.orm import Session
from app import repositories, schemas
from app.exceptions import ItemNaoEncontradoException

class UsuarioService:
    
    def __init__(self, repository: repositories.UsuarioRepository):
        self.repository = repository

    def get_all(self, db: Session):
        return self.repository.get_all(db)

    def get_by_id(self, db: Session, id: int):
        db_usuario = self.repository.get_by_id(db, id)
        if not db_usuario:
            raise ItemNaoEncontradoException(item_nome="Usuário", item_id=id)
        return db_usuario

    def create(self, db: Session, usuario: schemas.UsuarioCreate):
        return self.repository.create(db, usuario)

    def update(self, db: Session, id: int, usuario: schemas.UsuarioCreate):
        db_usuario = self.repository.update(db, id, usuario)
        if not db_usuario:
            raise ItemNaoEncontradoException(item_nome="Usuário", item_id=id)
        return db_usuario

    def delete(self, db: Session, id: int):
        db_usuario = self.repository.delete(db, id)
        if not db_usuario:
            raise ItemNaoEncontradoException(item_nome="Usuário", item_id=id)
        return db_usuario

class TrilhaService:
    
    def __init__(self, repository: repositories.TrilhaRepository):
        self.repository = repository

    def get_all(self, db: Session):
        return self.repository.get_all(db)

    def get_by_id(self, db: Session, id: int):
        db_trilha = self.repository.get_by_id(db, id)
        if not db_trilha:
            raise ItemNaoEncontradoException(item_nome="Trilha", item_id=id)
        return db_trilha

    def create(self, db: Session, trilha: schemas.TrilhaCreate):
        return self.repository.create(db, trilha)

    def update(self, db: Session, id: int, trilha: schemas.TrilhaCreate):
        db_trilha = self.repository.update(db, id, trilha)
        if not db_trilha:
            raise ItemNaoEncontradoException(item_nome="Trilha", item_id=id)
        return db_trilha

    def delete(self, db: Session, id: int):
        db_trilha = self.repository.delete(db, id)
        if not db_trilha:
            raise ItemNaoEncontradoException(item_nome="Trilha", item_id=id)
        return db_trilha