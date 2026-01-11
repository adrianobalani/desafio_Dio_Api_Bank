from pydantic import BaseModel

class Deposito(BaseModel):
    conta_id: int
    valor: float

class Saque(BaseModel):
    conta_id: int
    valor: float

class Transferencia(BaseModel):
    conta_origem: int
    conta_destino: int
    valor: float
