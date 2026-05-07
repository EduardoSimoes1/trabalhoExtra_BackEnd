"""adiciona_coluna_senha

Revision ID: 7848a2e6e3e0
Revises: 3d6ee922b61b
Create Date: 2026-05-07 19:31:08.865968

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '7848a2e6e3e0'
down_revision: Union[str, Sequence[str], None] = '3d6ee922b61b'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Adiciona a coluna 'senha' na tabela 'usuarios'
    op.add_column('usuarios', sa.Column('senha', sa.String(length=100), nullable=True))

def downgrade() -> None:
    # Remove a coluna 'senha' caso você precise desfazer a migração
    op.drop_column('usuarios', 'senha')