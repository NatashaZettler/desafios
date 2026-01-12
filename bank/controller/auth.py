from fastapi import APIRouter, HTTPException, status, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from schema.auth import Login, Token
from schema.conta import ContaIn, ContaOut
from serv.conta import service as conta_service
from serv.auth import hash_senha, verificar_senha, criar_token, verificar_token

router = APIRouter(prefix="/auth")
security = HTTPBearer()


@router.post("/registrar", status_code=status.HTTP_201_CREATED, response_model=ContaOut)
async def registrar(conta: ContaIn):
    conta_existe = await conta_service.buscar_por_numero(conta.numero_conta)
    if conta_existe:
        raise HTTPException(status_code=400, detail="Conta ja existe")

    senha_hash = hash_senha(conta.senha)
    conta_id = await conta_service.criar(conta.numero_conta, conta.titular, senha_hash)

    return {"id": conta_id, "numero_conta": conta.numero_conta, "titular": conta.titular, "saldo": 0.0}


@router.post("/login", response_model=Token)
async def login(credenciais: Login):
    conta = await conta_service.buscar_por_numero(credenciais.numero_conta)
    if not conta or not verificar_senha(credenciais.senha, conta.senha):
        raise HTTPException(status_code=401, detail="Credenciais invalidas")

    token = criar_token({"sub": str(conta.id)})
    return {"access_token": token, "token_type": "bearer"}


async def pegar_usuario_atual(credentials: HTTPAuthorizationCredentials = Depends(security)):
    token = credentials.credentials
    payload = verificar_token(token)
    if not payload:
        raise HTTPException(status_code=401, detail="Token invalido")

    conta_id = int(payload.get("sub"))
    conta = await conta_service.buscar_por_id(conta_id)
    if not conta:
        raise HTTPException(status_code=401, detail="Usuario nao encontrado")

    return conta
