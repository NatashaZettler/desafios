from databse import database, engine, metadata
from fastapi import FastAPI
from controller import auth, transacao
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    from models.conta import contas
    from models.transacao import transacoes
    await database.connect()
    metadata.create_all(engine)
    yield
    await database.disconnect()

app = FastAPI(
    title="API Bancaria",
    description="API simples para gerenciar contas e transacoes bancarias",
    version="1.0.0",
    lifespan=lifespan
)

app.include_router(auth.router)
app.include_router(transacao.router)

@app.get("/")
async def root():
    return {"message": "API Bancaria funcionando"}




