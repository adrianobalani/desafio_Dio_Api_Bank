from pydantic import BaseModel

class Conta(BaseModel):
    id: int | None = None
    cliente_id: int
    saldo: float = 0.0
    tipo: str
    status: str = "ativa"
