from fastapi import APIRouter, HTTPException
from src.api.models.cliente import Cliente

router = APIRouter(prefix="/clientes", tags=["Clientes"])

# banco em memória
clientes_db = []


@router.post("/", summary="Criar Cliente")
def criar_cliente(cliente: Cliente):
    cliente.id = len(clientes_db) + 1
    clientes_db.append(cliente)
    return cliente


@router.get("/", summary="Listar Clientes")
def listar_clientes():
    return clientes_db


@router.get("/{cliente_id}", summary="Obter Cliente por ID")
def obter_cliente(cliente_id: int):
    cliente = next((c for c in clientes_db if c.id == cliente_id), None)
    if not cliente:
        raise HTTPException(404, "Cliente não encontrado")
    return cliente


@router.delete("/{cliente_id}", summary="Deletar Cliente")
def deletar_cliente(cliente_id: int):
    cliente = next((c for c in clientes_db if c.id == cliente_id), None)
    if not cliente:
        raise HTTPException(404, "Cliente não encontrado")

    clientes_db.remove(cliente)
    return {"mensagem": "Cliente removido com sucesso"}
