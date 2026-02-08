# Mini ITSM

Sistema ITSM enxuto com API, painel web, autenticação e auditoria. Focado no core usado em empresas: abertura de incidentes, classificação, fluxo operacional e trilha de auditoria.

## Funcionalidades

- Cadastro de incidentes com impacto, urgência e prioridade calculada.
- Fluxo: abrir → atribuir → comentar → mudar status → resolver → fechar.
- Auditoria de alterações (quem mudou o quê e quando).
- Autenticação JWT + refresh token.
- Painel web com visão de dashboard, lista e usuários.

## Arquitetura

```
frontend (React) --> backend (FastAPI) --> PostgreSQL
```

## Requisitos

- Docker e Docker Compose

## Como rodar localmente

```bash
docker compose up --build
```

API disponível em `http://localhost:8000`.
Frontend disponível em `http://localhost:5173`.

## Variáveis de ambiente principais

| Variável | Descrição | Exemplo |
| --- | --- | --- |
| DATABASE_URL | String de conexão Postgres | `postgresql://postgres:postgres@db:5432/itsm` |
| JWT_SECRET | Segredo do JWT | `change-me` |

## Endpoints principais

- `POST /auth/login`
- `POST /incidents`
- `PATCH /incidents/{id}`
- `GET /incidents`
- `POST /incidents/{id}/comments`
- `GET /audit-logs`

## Deploy

- Frontend: Vercel/Netlify
- API: GCP Cloud Run ou Render
- Banco: Neon/Supabase

Veja a pasta `docs/` para detalhes de modelo e regras.
