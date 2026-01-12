from pydantic import BaseModel

class Login(BaseModel):
    numero_conta: str
    senha: str

class Token(BaseModel):
    access_token: str
    token_type: str
