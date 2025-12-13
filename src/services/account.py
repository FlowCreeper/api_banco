from src.database import database
from src.models.account import accounts
from src.schemas.account import AccountIn
from src.views.account import AccountOut


class AccountService:
    async def read_all(
        self, user_id: int, limit: int, skip: int = 0
    ) -> list[AccountOut]:
        query = (
            accounts.select()
            .where(accounts.c.user_id == user_id)
            .limit(limit)
            .offset(skip)
        )
        return await database.fetch_all(query)

    async def create(self, user_id: int, account: AccountIn) -> AccountOut:
        command = accounts.insert().values(user_id=user_id, balance=account.balance)
        account_id = await database.execute(command)

        query = accounts.select().where(accounts.c.id == account_id)
        return await database.fetch_one(query)
