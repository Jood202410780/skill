"""add soft delete fields

Revision ID: 69499cfb532e

Revises: 8eed4f833d96

Create Date: 2026-08-10 14:10:29.530619

"""

from typing import Sequence, Union

from alembic import op

import sqlalchemy as sa


# revision identifiers, used by Alembic.

revision: str = '69499cfb532e'

down_revision: Union[str, Sequence[str], None] = '8eed4f833d96'

branch_labels: Union[str, Sequence[str], None] = None

depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:

    """Upgrade schema."""

    # Add columns with a default value so existing rows get False.

    op.add_column(

        'courses',

        sa.Column(

            'is_deleted',

            sa.Boolean(),

            nullable=False,

            server_default=sa.false()

        )

    )

    op.add_column(

        'courses',

        sa.Column(

            'deleted_at',

            sa.DateTime(),

            nullable=True

        )

    )

    op.add_column(

        'skills',

        sa.Column(

            'is_deleted',

            sa.Boolean(),

            nullable=False,

            server_default=sa.false()

        )

    )

    op.add_column(

        'skills',

        sa.Column(

            'deleted_at',

            sa.DateTime(),

            nullable=True

        )

    )

    op.add_column(

        'users',

        sa.Column(

            'is_deleted',

            sa.Boolean(),

            nullable=False,

            server_default=sa.false()

        )

    )

    op.add_column(

        'users',

        sa.Column(

            'deleted_at',

            sa.DateTime(),

            nullable=True

        )

    )


def downgrade() -> None:

    """Downgrade schema."""

    op.drop_column('users', 'deleted_at')

    op.drop_column('users', 'is_deleted')

    op.drop_column('skills', 'deleted_at')

    op.drop_column('skills', 'is_deleted')

    op.drop_column('courses', 'deleted_at')

    op.drop_column('courses', 'is_deleted')
 