from pydantic import BaseModel
from datetime import datetime

class TransacaoIn(BaseModel):
    tipo: str
    valor: float
    descricao: str | None = None

class TransacaoOut(BaseModel):
    id: int
    conta_id: int
    tipo: str
    valor: float
    data: datetime
    descricao: str | None
