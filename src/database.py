import databases
import sqlalchemy

from src.libs.config import settings


database = databases.Database(settings.DATABASE_URL)
metadata = sqlalchemy.MetaData()

if settings.ENVIRONMENT == "production":
    engine = sqlalchemy.create_engine(settings.DATABASE_URL)
else:
    engine = sqlalchemy.create_engine(
        settings.DATABASE_URL, connect_args={"check_same_thread": False}
    )
