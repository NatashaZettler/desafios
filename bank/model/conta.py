import sqlalchemy as sa
from databse import metadata

contas = sa.Table('contas', metadata,
    sa.Column("id", sa.Integer, primary_key=True),
    sa.Column("numero_conta", sa.String(50), nullable=False, unique=True),
    sa.Column("titular", sa.String(150), nullable=False),
    sa.Column("saldo", sa.Float, default=0.0),
    sa.Column("senha", sa.String(255), nullable=False),
)
