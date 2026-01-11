from pydantic import BaseModel
from datetime import datetime

class Registro(BaseModel):
    tipo: str
    valor: float
    descricao: str
    data: datetime
