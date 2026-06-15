# FastAPI Product CRUD

API REST de gerenciamento de produtos com FastAPI, PostgreSQL e Docker. Testes automatizados com Pytest.

## Stack

- **FastAPI** + **Uvicorn** — framework e servidor ASGI
- **SQLAlchemy 2.0** — ORM
- **PostgreSQL 16** — banco relacional em container
- **Docker** + **Docker Compose** — orquestração
- **Pytest** + **httpx** — testes automatizados (com SQLite em memória)

## Estrutura

```
fastapi-crud/
├── app/
│   ├── main.py            # bootstrap FastAPI
│   ├── database.py        # engine, sessão, Base
│   ├── models.py          # modelo SQLAlchemy Product
│   ├── schemas.py         # schemas Pydantic
│   ├── crud.py            # operações de banco
│   └── routers/products.py# endpoints CRUD
├── tests/
│   ├── conftest.py        # fixtures (TestClient + SQLite memória)
│   └── test_products.py   # testes CRUD
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── pytest.ini
└── .env.example
```

## Entidade

`Product` — `id`, `name`, `description`, `price`, `stock`.

## Endpoints

| Método | Rota                  | Descrição           | Sucesso |
|--------|-----------------------|---------------------|---------|
| POST   | `/products/`          | Cria produto        | 201     |
| GET    | `/products/`          | Lista produtos      | 200     |
| GET    | `/products/{id}`      | Busca por id        | 200     |
| PUT    | `/products/{id}`      | Atualiza produto    | 200     |
| DELETE | `/products/{id}`      | Remove produto      | 204     |
| GET    | `/health`             | Healthcheck         | 200     |

Docs interativas: `http://localhost:8000/docs`.

## Variáveis de ambiente

Copie `.env.example` para `.env` e ajuste se necessário:

```
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres
POSTGRES_DB=appdb
DATABASE_URL=postgresql+psycopg2://postgres:postgres@db:5432/appdb
```

## Executar a aplicação

Pré-requisito: Docker + Docker Compose.

```bash
docker compose up --build
```

API disponível em `http://localhost:8000`. Postgres em `localhost:5432`.

Parar:

```bash
docker compose down
```

Limpar volume do banco:

```bash
docker compose down -v
```

## Executar testes

Os testes usam SQLite em memória e não dependem do Postgres.

### Localmente

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/Mac: source .venv/bin/activate
pip install -r requirements.txt
pytest
```

### Dentro do container

```bash
docker compose run --rm api pytest
```

## Exemplos de uso

```bash
# criar
curl -X POST http://localhost:8000/products/ \
  -H "Content-Type: application/json" \
  -d '{"name":"Coffee","description":"Arabica","price":19.9,"stock":10}'

# listar
curl http://localhost:8000/products/

# atualizar
curl -X PUT http://localhost:8000/products/1 \
  -H "Content-Type: application/json" \
  -d '{"price":24.5}'

# deletar
curl -X DELETE http://localhost:8000/products/1
```
