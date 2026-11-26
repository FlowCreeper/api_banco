# API Banco

API REST para gerenciamento de contas correntes e movimentações financeiras, desenvolvida com FastAPI.

A aplicação permite registrar usuários, autenticar com JWT, criar contas, consultar saldos e registrar depósitos ou saques. As operações de transação são executadas dentro de uma transação de banco de dados e o saldo só é alterado após um saque válido.

## Tecnologias

- Python 3.12
- FastAPI
- SQLAlchemy 2
- Databases
- Alembic
- Pydantic Settings
- PyJWT
- bcrypt
- SQLite (configuração padrão para desenvolvimento)

## Estrutura do projeto

```text
api_banco/
├── src/
│   ├── controllers/      # Rotas HTTP
│   ├── libs/             # Configuração, segurança e exceções
│   ├── models/           # Definição das tabelas SQLAlchemy
│   ├── schemas/          # Payloads de entrada
│   ├── services/         # Regras de negócio
│   ├── views/            # Payloads de saída
│   ├── database.py       # Conexão e engine do banco
│   └── main.py           # Aplicação FastAPI
├── migrations/           # Migrações Alembic
├── alembic.ini
├── makefile
└── pyproject.toml
```

## Pré-requisitos

- Python 3.12
- Poetry
- Make (opcional no Windows)

Instale o Poetry, caso ainda não esteja disponível:

```bash
pip install poetry
```

## Instalação

Clone o projeto e instale as dependências:

```bash
git clone https://github.com/FlowCreeper/api_banco.git
cd api_banco
poetry install
```

Crie um arquivo `.env` na raiz do projeto:

```dotenv
DATABASE_URL=sqlite:///./api_banco.db
ENVIRONMENT=development
```

Execute as migrações:

```bash
poetry run alembic upgrade head
```

## Executando a API

Com Poetry:

```bash
poetry run fastapi dev src/main.py
```

Ou utilize o alvo disponível no Makefile:

```bash
make run
```

A API ficará disponível em:

- Aplicação: http://127.0.0.1:8000
- Swagger UI: http://127.0.0.1:8000/docs
- OpenAPI: http://127.0.0.1:8000/openapi.json

## Configuração

| Variável | Obrigatória | Padrão | Descrição |
|---|---:|---|---|
| `DATABASE_URL` | Sim | - | URL de conexão SQLAlchemy |
| `ENVIRONMENT` | Não | `production` | Define o comportamento da engine SQLAlchemy |

Exemplo com SQLite:

```dotenv
DATABASE_URL=sqlite:///./api_banco.db
ENVIRONMENT=development
```

## Autenticação

O login retorna um JWT com validade de uma hora. Envie o token nos endpoints protegidos no cabeçalho:

```http
Authorization: Bearer <access_token>
```

O acesso não autorizado retorna `401`; contas ou usuários não encontrados podem retornar `404`.

## Endpoints

### Autenticação

#### Registrar usuário

```http
POST /auth/register
Content-Type: application/json
```

```json
{
  "name": "caio",
  "password": "senha-segura"
}
```

#### Entrar

```http
POST /auth/login
Content-Type: application/json
```

```json
{
  "name": "caio",
  "password": "senha-segura"
}
```

Resposta:

```json
{
  "access_token": "<jwt>"
}
```

### Contas

Todos os endpoints desta seção exigem autenticação.

#### Criar conta

```http
POST /accounts
Authorization: Bearer <access_token>
Content-Type: application/json
```

```json
{
  "balance": 1000.00
}
```

#### Listar contas do usuário autenticado

```http
GET /accounts?limit=10&skip=0
Authorization: Bearer <access_token>
```

`limit` é obrigatório; `skip` tem valor padrão `0`.

#### Listar transações de uma conta

```http
GET /accounts/{id}/transactions?limit=10&skip=0
Authorization: Bearer <access_token>
```

### Transações

#### Criar transação

```http
POST /transactions
Authorization: Bearer <access_token>
Content-Type: application/json
```

Depósito:

```json
{
  "account_id": 1,
  "type": "deposit",
  "amount": 250.00
}
```

Saque:

```json
{
  "account_id": 1,
  "type": "withdrawal",
  "amount": 50.00
}
```

Os tipos válidos são `deposit` e `withdrawal`. Um saque cujo valor seja maior que o saldo disponível resulta em conflito HTTP `409`.

## Migrações

Criar uma nova migração após alterar os modelos:

```bash
poetry run alembic revision --autogenerate -m "descricao_da_migracao"
```

Aplicar todas as migrações pendentes:

```bash
poetry run alembic upgrade head
```

Reverter a última migração:

```bash
poetry run alembic downgrade -1
```

## Tratamento de erros

| Status | Situação |
|---|---|
| `401` | Token ausente, inválido ou expirado |
| `404` | Conta ou usuário não encontrado |
| `409` | Usuário já existente ou regra de negócio violada |

## Banco de dados

As tabelas principais são:

- `users`: usuários cadastrados
- `accounts`: contas vinculadas a usuários
- `transactions`: depósitos e saques vinculados às contas

## Licença

Este projeto não possui uma licença definida.
