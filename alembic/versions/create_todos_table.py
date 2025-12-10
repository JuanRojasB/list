"""create todos table

Revision ID: 9b1c2d3e4f56
Revises: 7d4afdfb4f03
Create Date: 2025-12-09 00:00:00.000000
"""

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = '9b1c2d3e4f56'
down_revision = '7d4afdfb4f03'
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        'todos',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('title', sa.String(length=255), nullable=False),
        sa.Column('description', sa.String(length=1024), nullable=True),
        sa.Column('status', sa.String(length=20), nullable=False, server_default='pending'),
        sa.Column('created_at', sa.DateTime(), nullable=False, server_default=sa.func.now()),
    )
    op.create_index('ix_todos_id', 'todos', ['id'])


def downgrade():
    op.drop_index('ix_todos_id', table_name='todos')
    op.drop_table('todos')
