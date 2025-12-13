import sqlalchemy

from src.database import metadata
from src.schemas.transaction import TransactionType

transactions = sqlalchemy.Table(
    "transactions",
    metadata,
    sqlalchemy.Column("id", sqlalchemy.Integer, primary_key=True),
    sqlalchemy.Column(
        "account_id",
        sqlalchemy.Integer,
        sqlalchemy.ForeignKey("accounts.id"),
        nullable=False,
    ),
    sqlalchemy.Column(
        "type",
        sqlalchemy.Enum(TransactionType, name="transaction_types"),
        nullable=False,
    ),
    sqlalchemy.Column("amount", sqlalchemy.Numeric(10, 2), nullable=False),
    sqlalchemy.Column(
        "timestamp", sqlalchemy.TIMESTAMP(timezone=True), default=sqlalchemy.func.now()
    ),
)
