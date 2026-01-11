from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from datetime import datetime, timedelta
import jwt

router = APIRouter(prefix="/auth")

SECRET = "meusecretobanco"

class Login(BaseModel):
    username: str
    password: str

def criar_token(dados: dict):
    dados["exp"] = datetime.utcnow() + timedelta(hours=1)
    return jwt.encode(dados, SECRET, algorithm="HS256")

def validar_token(token: str):
    try:
        jwt.decode(token, SECRET, algorithms=["HS256"])
        return True
    except:
        raise HTTPException(status_code=401, detail="Token inválido")

@router.post("/login")
def login(body: Login):
    if body.username != "admin" or body.password != "123":
        raise HTTPException(status_code=401, detail="Credenciais inválidas.")

    token = criar_token({"user": body.username})
    return {"access_token": token}
