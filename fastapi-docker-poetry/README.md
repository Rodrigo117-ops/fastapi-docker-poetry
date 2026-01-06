# FastAPI + Docker + Poetry

Aplicação FastAPI executada em contêiner utilizando Docker, Docker Compose e Poetry.

---

## Requisitos

- Docker  
- Docker Compose  

> O desenvolvimento local pode ser feito com Podman, mas o projeto é totalmente compatível com Docker Compose.

---

## Como executar

### 1. Clonar o repositório
```bash
git clone <URL_DO_REPOSITORIO>
cd fastapi-docker-poetry

2. Criar o arquivo de variáveis de ambiente
cp .env.example .env

3. Subir a aplicação
docker-compose up --build -d

Acessar a aplicação

API: http://localhost:8000

Documentação Swagger: http://localhost:8000/docs

Health check: http://localhost:8000/health

Parar a aplicação
docker-compose down