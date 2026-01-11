from fastapi import APIRouter, HTTPException
from src.api.models.conta import Conta

router = APIRouter(prefix="/contas", tags=["Contas"])

contas_db = []


@router.post("/", summary="Criar Conta")
def criar_conta(conta: Conta):
    conta.id = len(contas_db) + 1
    contas_db.append(conta)
    return conta


@router.get("/", summary="Listar Contas")
def listar_contas():
    return contas_db


@router.get("/{conta_id}", summary="Obter Conta por ID")
def obter_conta(conta_id: int):
    conta = next((c for c in contas_db if c.id == conta_id), None)
    if not conta:
        raise HTTPException(404, "Conta não encontrada")
    return conta


@router.delete("/{conta_id}", summary="Deletar Conta")
def deletar_conta(conta_id: int):
    conta = next((c for c in contas_db if c.id == conta_id), None)
    if not conta:
        raise HTTPException(404, "Conta não encontrada")

    contas_db.remove(conta)
    return {"mensagem": "Conta removida com sucesso"}
