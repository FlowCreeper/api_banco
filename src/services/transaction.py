from src.database import database
from src.libs.exceptions import AccountNotFoundError, BusinessError
from src.models.account import accounts
from src.models.transaction import TransactionType, transactions
from src.schemas.transaction import TransactionIn
from src.views.transaction import TransactionOut


class TransactionService:
    async def read_all(
        self,
        user_id: int,
        account_id: int,
        limit: int,
        skip: int = 0,
    ) -> list[TransactionOut]:
        query = (
            transactions.select()
            .select_from(
                transactions.join(
                    accounts,
                    transactions.c.account_id == accounts.c.id,
                )
            )
            .where(
                accounts.c.user_id == user_id,
                transactions.c.account_id == account_id,
            )
            .limit(limit)
            .offset(skip)
        )
        return await database.fetch_all(query)

    @database.transaction()
    async def create(self, user_id: int, transaction: TransactionIn) -> TransactionOut:
        # Fetch account
        query = accounts.select().where(accounts.c.id == transaction.account_id)
        account = await database.fetch_one(query)

        if not account:
            raise AccountNotFoundError

        # Authorization check
        if account.user_id != user_id:
            raise AccountNotFoundError

        # Business rules
        if transaction.type == TransactionType.WITHDRAWAL:
            balance = float(account.balance) - transaction.amount
            if balance < 0:
                raise BusinessError
        else:
            balance = float(account.balance) + transaction.amount

        # Create transaction
        transaction_id = await self.__register_transaction(transaction)

        # Update account balance
        await self.__update_account_balance(transaction.account_id, balance)

        query = transactions.select().where(transactions.c.id == transaction_id)
        return await database.fetch_one(query)

    async def __update_account_balance(self, account_id: int, balance: float) -> None:
        command = (
            accounts.update().where(accounts.c.id == account_id).values(balance=balance)
        )
        await database.execute(command)

    async def __register_transaction(self, transaction: TransactionIn) -> int:
        command = transactions.insert().values(
            account_id=transaction.account_id,
            type=transaction.type,
            amount=transaction.amount,
        )
        return await database.execute(command)
