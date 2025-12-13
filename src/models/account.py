import sqlalchemy

from src.database import metadata

accounts = sqlalchemy.Table(
    "accounts",
    metadata,
    sqlalchemy.Column("id", sqlalchemy.Integer, primary_key=True),
    sqlalchemy.Column("user_id", sqlalchemy.Integer, nullable=False, index=True),
    sqlalchemy.Column("balance", sqlalchemy.Numeric(10, 2), nullable=False, default=0),
    sqlalchemy.Column(
        "created_at", sqlalchemy.TIMESTAMP(timezone=True), default=sqlalchemy.func.now()
    ),
)
