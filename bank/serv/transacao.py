from models.transacao import transacoes
from databse import database
from datetime import datetime, UTC


class TransacaoService:
    async def criar(self, conta_id: int, tipo: str, valor: float, descricao: str = None):
        query = transacoes.insert().values(
            conta_id=conta_id,
            tipo=tipo,
            valor=valor,
            data=datetime.now(UTC),
            descricao=descricao
        )
        transacao_id = await database.execute(query)
        return transacao_id

    async def buscar_por_conta(self, conta_id: int):
        query = transacoes.select().where(transacoes.c.conta_id == conta_id)
        return await database.fetch_all(query)


service = TransacaoService()
