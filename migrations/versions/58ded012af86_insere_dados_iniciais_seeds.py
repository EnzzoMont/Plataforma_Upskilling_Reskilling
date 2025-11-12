"""Insere dados iniciais (seeds)

Revision ID: 58ded012af86
Revises: d0480ffbccb6
Create Date: 2025-11-12 18:30:00.000000

"""
from alembic import op
import sqlalchemy as sa

revision = '58ded012af86'
down_revision = 'd0480ffbccb6'
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute(
        """
        INSERT INTO competencias (nome, categoria, descricao) VALUES
        ('Inteligência Artificial', 'Tecnologia', 'Competência em IA e Machine Learning'),
        ('Análise de Dados', 'Tecnologia', 'Habilidade em analisar grandes volumes de dados'),
        ('Empatia', 'Humana', 'Capacidade de se colocar no lugar do outro'),
        ('Colaboração', 'Humana', 'Habilidade de trabalhar em equipe'),
        ('Green Tech', 'Gestão', 'Conhecimento em tecnologias sustentáveis');
        """
    )
    
    op.execute(
        """
        INSERT INTO trilhas (nome, descricao, nivel, carga_horaria, foco_principal) VALUES
        ('Especialista em IA 2030', 'Trilha completa para IA', 'AVANCADO', 120, 'IA'),
        ('Analista de Dados do Futuro', 'Foco em Big Data e BI', 'INTERMEDIARIO', 80, 'Dados'),
        ('Liderança Humanizada', 'Foco em Soft Skills', 'INICIANTE', 40, 'Soft Skills');
        """
    )


def downgrade() -> None:
    op.execute("DELETE FROM trilhas WHERE foco_principal IN ('IA', 'Dados', 'Soft Skills');")
    op.execute("DELETE FROM competencias WHERE categoria IN ('Tecnologia', 'Humana', 'Gestão');")