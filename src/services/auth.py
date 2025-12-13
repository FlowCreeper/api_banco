from src.database import database
from src.models.user import users
from src.schemas.auth import LoginIn, RegisterIn
from src.views.auth import LoginOut, RegisterOut
from src.libs.security import sign_jwt, hash_password, verify_password
from src.libs.exceptions import UserNotFound, BusinessError


class AuthService:
    async def login(self, data: LoginIn) -> LoginOut:
        query = users.select().where((users.c.name == data.name))
        user = await database.fetch_one(query)
        # Checks if user with that name exists
        if not user:
            raise UserNotFound

        # Verifies if the password matchs
        if not verify_password(plain=data.password, hashed=user.password):
            raise UserNotFound

        token = sign_jwt(user.id)
        return token

    async def register(self, data: RegisterIn) -> RegisterOut:
        # Check if user already exists
        existing = await database.fetch_one(
            users.select().where(users.c.name == data.name)
        )
        if existing:
            raise BusinessError

        # Hash the plaintext password
        hashed_pw = hash_password(data.password)

        # Insert the user in the database
        insert_query = users.insert().values(name=data.name, password=hashed_pw)
        user_id = await database.execute(insert_query)

        query = users.select().where(users.c.id == user_id)
        return await database.fetch_one(query)
