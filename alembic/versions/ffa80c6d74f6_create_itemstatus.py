"""create itemstatus

Revision ID: ffa80c6d74f6
Revises: e04dbb8b30e6
Create Date: 2026-03-04 17:40:19.655639

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'ffa80c6d74f6'
down_revision: Union[str, Sequence[str], None] = 'e04dbb8b30e6'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    status_enum = sa.Enum('available', 'sold_out', 'coming_soon', name='itemstatus')
    status_enum.create(op.get_bind(), checkfirst=True)


def downgrade() -> None:
    """Downgrade schema."""
    status_enum = sa.Enum('available', 'sold_out', 'coming_soon', name='itemstatus')
    status_enum.drop(op.get_bind(), checkfirst=True)
