from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel

from src.api.models.conta import Conta
from src.api.routes.conta_route import contas_db
from src.api.routes.historico_route import salvar_registro
from src.api.routes.auth import validar_token   # 🔐 IMPORTANTE: valida token JWT

from fastapi import Depends




router = APIRouter(prefix="/transacoes")


# -----------------------------
# MODELOS DE REQUISIÇÃO
# -----------------------------

class DepositoRequest(BaseModel):
    conta_id: int
    valor: float


class SaqueRequest(BaseModel):
    conta_id: int
    valor: float


class TransferenciaRequest(BaseModel):
    conta_origem: int
    conta_destino: int
    valor: float


# -----------------------------
# FUNÇÕES DE UTILIDADE
# -----------------------------

def buscar_conta(conta_id: int):
    """Busca uma conta pelo ID dentro do banco em memória."""
    return next((c for c in contas_db if c.id == conta_id), None)


# -----------------------------
# ROTAS
# -----------------------------
@router.post("/deposito", dependencies=[Depends(validar_token)])


# DEPÓSITO
@router.post("/deposito", summary="Fazer Depósito",
             dependencies=[Depends(validar_token)])
def fazer_deposito(body: DepositoRequest):

    conta = buscar_conta(body.conta_id)
    if not conta:
        raise HTTPException(status_code=404, detail="Conta não encontrada.")

    if body.valor <= 0:
        raise HTTPException(status_code=400,
                            detail="O valor do depósito deve ser maior que zero.")

    conta.saldo += body.valor

    salvar_registro(conta.id, "depósito", body.valor,
                    f"Depósito de R$ {body.valor}")

    return {
        "mensagem": "Depósito realizado com sucesso.",
        "saldo_atual": conta.saldo
    }


# SAQUE
@router.post("/saque", summary="Fazer Saque",
             dependencies=[Depends(validar_token)])
def fazer_saque(body: SaqueRequest):

    conta = buscar_conta(body.conta_id)
    if not conta:
        raise HTTPException(status_code=404, detail="Conta não encontrada.")

    if body.valor <= 0:
        raise HTTPException(status_code=400,
                            detail="O valor do saque deve ser maior que zero.")

    if conta.saldo < body.valor:
        raise HTTPException(status_code=400, detail="Saldo insuficiente.")

    conta.saldo -= body.valor

    salvar_registro(conta.id, "saque", body.valor,
                    f"Saque de R$ {body.valor}")

    return {
        "mensagem": "Saque realizado com sucesso.",
        "saldo_atual": conta.saldo
    }


# TRANSFERÊNCIA
@router.post("/transferencia", summary="Fazer Transferência",
             dependencies=[Depends(validar_token)])
def fazer_transferencia(body: TransferenciaRequest):

    origem = buscar_conta(body.conta_origem)
    destino = buscar_conta(body.conta_destino)

    if not origem:
        raise HTTPException(status_code=404,
                            detail="Conta de origem não encontrada.")

    if not destino:
        raise HTTPException(status_code=404,
                            detail="Conta de destino não encontrada.")

    if body.valor <= 0:
        raise HTTPException(status_code=400,
                            detail="O valor da transferência deve ser maior que zero.")

    if origem.saldo < body.valor:
        raise HTTPException(status_code=400,
                            detail="Saldo insuficiente na conta de origem.")

    origem.saldo -= body.valor
    destino.saldo += body.valor

    salvar_registro(origem.id, "transferencia_envio", body.valor,
                    f"Transferência enviada: R$ {body.valor} para conta {destino.id}")

    salvar_registro(destino.id, "transferencia_recebida", body.valor,
                    f"Transferência recebida: R$ {body.valor} da conta {origem.id}")

    return {
        "mensagem": "Transferência realizada com sucesso.",
        "saldo_origem": origem.saldo,
        "saldo_destino": destino.saldo
    }
