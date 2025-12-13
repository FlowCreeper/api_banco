from pydantic import BaseModel, PositiveFloat


class AccountIn(BaseModel):
    balance: PositiveFloat
