from fastapi import APIRouter
from datetime import datetime
from src.api.models.historico import Registro

router = APIRouter(prefix="/historico")

# Armazenamento em memória
# Formato:
# historicos_db = {
#     1: [Registro(...), Registro(...)],
#     2: [...],
# }
historicos_db = {}


# ------------------------------------------------------------
# FUNÇÃO UTILIZADA POR OUTRAS ROTAS (DEPÓSITO, SAQUE, TRANSFERÊNCIA)
# ------------------------------------------------------------
def salvar_registro(conta_id: int, tipo: str, valor: float, descricao: str):
    """Salva um registro de histórico em memória para a conta informada."""
    
    if conta_id not in historicos_db:
        historicos_db[conta_id] = []

    historicos_db[conta_id].append(
        Registro(
            tipo=tipo,
            valor=valor,
            descricao=descricao,
            data=datetime.now(),
        )
    )


# ------------------------------------------------------------
# ROTAS DO HISTÓRICO
# ------------------------------------------------------------
@router.get("/{conta_id}")
def obter_historico(conta_id: int):
    """Retorna o extrato (histórico de transações) da conta."""

    if conta_id not in historicos_db:
        return {"mensagem": "Nenhum histórico encontrado para esta conta."}

    return historicos_db[conta_id]
