from pydantic import BaseModel, AwareDatetime, NaiveDatetime


class LoginOut(BaseModel):
    access_token: str


class RegisterOut(BaseModel):
    name: str
    created_at: AwareDatetime | NaiveDatetime
