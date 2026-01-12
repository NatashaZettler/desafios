from fastapi import APIRouter, HTTPException, status, Depends
from schema.transacao import TransacaoIn, TransacaoOut
from schema.conta import ContaOut
from serv.transacao import service as transacao_service
from serv.conta import service as conta_service
from controller.auth import pegar_usuario_atual

router = APIRouter(prefix="/transacoes")


@router.post("/deposito", status_code=status.HTTP_201_CREATED, response_model=TransacaoOut)
async def depositar(transacao: TransacaoIn, conta_atual=Depends(pegar_usuario_atual)):
    if transacao.valor <= 0:
        raise HTTPException(status_code=400, detail="Valor deve ser positivo")

    novo_saldo = conta_atual.saldo + transacao.valor
    await conta_service.atualizar_saldo(conta_atual.id, novo_saldo)

    transacao_id = await transacao_service.criar(
        conta_atual.id,
        "deposito",
        transacao.valor,
        transacao.descricao
    )

    return {
        "id": transacao_id,
        "conta_id": conta_atual.id,
        "tipo": "deposito",
        "valor": transacao.valor,
        "data": None,
        "descricao": transacao.descricao
    }


@router.post("/saque", status_code=status.HTTP_201_CREATED, response_model=TransacaoOut)
async def sacar(transacao: TransacaoIn, conta_atual=Depends(pegar_usuario_atual)):
    if transacao.valor <= 0:
        raise HTTPException(status_code=400, detail="Valor deve ser positivo")

    if conta_atual.saldo < transacao.valor:
        raise HTTPException(status_code=400, detail="Saldo insuficiente")

    novo_saldo = conta_atual.saldo - transacao.valor
    await conta_service.atualizar_saldo(conta_atual.id, novo_saldo)

    transacao_id = await transacao_service.criar(
        conta_atual.id,
        "saque",
        transacao.valor,
        transacao.descricao
    )

    return {
        "id": transacao_id,
        "conta_id": conta_atual.id,
        "tipo": "saque",
        "valor": transacao.valor,
        "data": None,
        "descricao": transacao.descricao
    }


@router.get("/extrato", response_model=list[TransacaoOut])
async def extrato(conta_atual=Depends(pegar_usuario_atual)):
    transacoes = await transacao_service.buscar_por_conta(conta_atual.id)
    return transacoes


@router.get("/saldo", response_model=ContaOut)
async def saldo(conta_atual=Depends(pegar_usuario_atual)):
    return {
        "id": conta_atual.id,
        "numero_conta": conta_atual.numero_conta,
        "titular": conta_atual.titular,
        "saldo": conta_atual.saldo
    }
