from sqlalchemy import Column, String, Integer, DATE, TEXT, BIGINT
from app.database import Base 
from sqlalchemy import Column, String, Integer, DATE, TEXT, BIGINT, Table, ForeignKey

class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(BIGINT, primary_key=True, autoincrement=True) 
    nome = Column(String(100), nullable=False) 
    email = Column(String(150), nullable=False, unique=True) 
    area_atuacao = Column(String(100)) 
    nivel_carreira = Column(String(50)) 
    data_cadastro = Column(DATE, nullable=False) 

class Trilha(Base):
    __tablename__ = "trilhas"

    id = Column(BIGINT, primary_key=True, autoincrement=True) 
    nome = Column(String(150), nullable=False) 
    descricao = Column(TEXT) 
    nivel = Column(String(50), nullable=False) 
    carga_horaria = Column(Integer, nullable=False) 
    foco_principal = Column(String(100)) 

trilha_competencia = Table(
    'trilha_competencia',
    Base.metadata,
    Column('trilha_id', BIGINT, ForeignKey('trilhas.id'), primary_key=True),
    Column('competencia_id', BIGINT, ForeignKey('competencias.id'), primary_key=True)
)

class Competencia(Base):
    __tablename__ = "competencias"

    id = Column(BIGINT, primary_key=True, autoincrement=True)
    nome = Column(String(100), nullable=False)
    categoria = Column(String(100))
    descricao = Column(TEXT)

class Matricula(Base):
    __tablename__ = "matriculas"

    id = Column(BIGINT, primary_key=True, autoincrement=True)
    usuario_id = Column(BIGINT, ForeignKey('usuarios.id'), nullable=False)
    trilha_id = Column(BIGINT, ForeignKey('trilhas.id'), nullable=False)
    data_inscricao = Column(DATE, nullable=False)
    status = Column(String(50), nullable=False)