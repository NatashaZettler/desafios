from pydantic import BaseModel
from typing import Optional

class ContaIn(BaseModel):
    numero_conta: str
    titular: str
    senha: str

class ContaOut(BaseModel):
    id: int
    numero_conta: str
    titular: str
    saldo: float
