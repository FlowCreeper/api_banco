import sqlalchemy

from src.database import metadata

users = sqlalchemy.Table(
    "users",
    metadata,
    sqlalchemy.Column("id", sqlalchemy.Integer, primary_key=True),
    sqlalchemy.Column("name", sqlalchemy.VARCHAR(21), nullable=False),
    sqlalchemy.Column("password", sqlalchemy.VARCHAR(21), nullable=False),
    sqlalchemy.Column(
        "created_at", sqlalchemy.TIMESTAMP(timezone=True), default=sqlalchemy.func.now()
    ),
)
