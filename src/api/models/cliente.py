from pydantic import BaseModel

class Cliente(BaseModel):
    id: int | None = None
    nome: str
    email: str
    cpf: str
