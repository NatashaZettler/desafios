from models.conta import contas
from databse import database
from fastapi import HTTPException


class ContaService:
    async def criar(self, numero_conta: str, titular: str, senha_hash: str):
        query = contas.insert().values(numero_conta=numero_conta, titular=titular, senha=senha_hash, saldo=0.0)
        conta_id = await database.execute(query)
        return conta_id

    async def buscar_por_numero(self, numero_conta: str):
        query = contas.select().where(contas.c.numero_conta == numero_conta)
        return await database.fetch_one(query)

    async def buscar_por_id(self, conta_id: int):
        query = contas.select().where(contas.c.id == conta_id)
        return await database.fetch_one(query)

    async def atualizar_saldo(self, conta_id: int, novo_saldo: float):
        query = contas.update().where(contas.c.id == conta_id).values(saldo=novo_saldo)
        await database.execute(query)


service = ContaService()
