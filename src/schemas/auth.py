from pydantic import BaseModel


class LoginIn(BaseModel):
    name: str
    password: str


class RegisterIn(BaseModel):
    name: str
    password: str
