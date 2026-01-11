# 🏦 API Bancária Assíncrona com FastAPI

Este projeto foi desenvolvido como parte do desafio da DIO.  
A API simula operações bancárias, incluindo criação de clientes, contas, transações e autenticação via JWT.

---

### Autenticação JWT
- Login retorna um token JWT.
- Endpoints protegidos exigem `Authorization: Bearer <token>`.

### Clientes
- Criar cliente
- Listar clientes
- Buscar cliente por ID
- Deletar cliente

### Contas
- Criar conta
- Listar contas
- Buscar conta por ID
- Deletar conta

### Transações
- Depósito
- Saque
- Transferência

### Extrato (Histórico)
- Exibe o histórico de operações por conta

---

## Tecnologias Utilizadas

- Python 3.12+
- FastAPI
- Uvicorn
- PyJWT
- Pydantic
- Poetry (gerenciador de dependências)

