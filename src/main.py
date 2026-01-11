from fastapi import FastAPI
from src.api.routes.cliente_route import router as cliente_router
from src.api.routes.conta_route import router as conta_router
from src.api.routes.transacao_route import router as transacao_router
from src.api.routes.historico_route import router as historico_router
from src.api.routes.auth import router as auth_router


app = FastAPI(
    title="API Bancária - Desafio DIO",
    version="1.0.0",
    description="API com FastAPI, transações bancárias, histórico e autenticação JWT."
)


# ------------------------------
# ROTAS
# ------------------------------
app.include_router(auth_router)          # /auth
app.include_router(cliente_router)       # /clientes
app.include_router(conta_router)         # /contas
app.include_router(transacao_router)     # /transacoes
app.include_router(historico_router)     # /historico


# ------------------------------
# ROTA PRINCIPAL
# ------------------------------
@app.get("/")
def root():
    return {
        "message": "API do Banco funcionando!",
        "status": "online",
        "versao": "1.0"
    }
