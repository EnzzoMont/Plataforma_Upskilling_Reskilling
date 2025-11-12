from pydantic import BaseModel, EmailStr
from datetime import date

class UsuarioBase(BaseModel):
    nome: str
    email: EmailStr
    area_atuacao: str | None = None
    nivel_carreira: str | None = None

class UsuarioCreate(UsuarioBase):
    pass

class UsuarioRead(UsuarioBase):
    id: int
    data_cadastro: date

    class Config:
        from_attributes = True

class TrilhaBase(BaseModel):
    nome: str
    descricao: str | None = None
    nivel: str
    carga_horaria: int
    foco_principal: str | None = None

class TrilhaCreate(TrilhaBase):
    pass

class TrilhaRead(TrilhaBase):
    id: int

    class Config:
        from_attributes = True