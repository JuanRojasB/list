# Actividad Final Integradora: Todo List Fullstack (Monorepo)

Proyecto monorepo con frontend en React (Vite) y dos opciones de backend (Express/Node.js y FastAPI/Python). Base de datos con dos opciones (MySQL y MongoDB). Incluye CI/CD, documentación y guías de despliegue.

## Stack
- Frontend: React + Vite
- Backend: Express (Node.js) y FastAPI (Python)
- DB: MySQL y MongoDB
- CI/CD: GitHub Actions
- Deploy: Frontend en Vercel, Backend en Render, DB en Railway

## Requisitos Previos
- Node.js 18+ y npm
- Python 3.10+
- Opcional: Docker

## Elección de Backend y Base de Datos
- `DATABASE_TYPE` controla el tipo de DB (mysql|mongodb)
- Puede ejecutar `backend-express` o `backend-fastapi`. Elija uno según preferencia. Ambas implementan las mismas rutas.

## Variables de Entorno
Copiar `.env.example` a `.env` y completar:
```
DATABASE_TYPE=mysql|mongodb
DATABASE_URL=mysql+pymysql://user:pass@host:3306/list
MONGODB_URI=mongodb+srv://user:pass@host/dbname
PORT=8080
FRONTEND_URL=http://localhost:5173
VITE_API_URL=http://localhost:8080
JWT_SECRET=...
```
En Vercel configurar `VITE_API_URL` apuntando al backend en Render.

## Ejecutar en local
### Frontend
```
cd frontend
npm install
npm run dev
```
### Backend Express
```
cd backend-express
npm install
npm run dev
```
### Backend FastAPI
```
cd backend-fastapi
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8080
```

## Tests
- Frontend: `cd frontend && npm test`
- Backend Express: `cd backend-express && npm test`
- Backend FastAPI: `cd backend-fastapi && pytest`

## Despliegue
- Frontend → Vercel: build `npm run build`, output `dist`, env `VITE_API_URL`
- Backend → Render: Express `npm start`; FastAPI `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
- DB → Railway: crear MySQL o MongoDB y usar `DATABASE_URL`/`MONGODB_URI`

## Arquitectura y Modelo
Campos: `id`, `title`, `description`, `status` (pending|completed), `created_at`, `user_id (opcional)`

## Criterios de Evaluación
| Criterio | Peso |
|---|---|
| Funcionalidad CRUD | 30% |
| Calidad de código | 20% |
| Tests y CI | 20% |
| Despliegue en nube | 20% |
| Documentación | 10% |

Ver `ARQUITECTURA.md` y `API.md` para más detalles.
