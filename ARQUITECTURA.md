# Arquitectura

## Diagrama textual
- UI (React/Vite) → `VITE_API_URL`
- API (Express o FastAPI) → Routers `/api/todos`
- DB (MySQL o MongoDB) → Conexión según `DATABASE_TYPE`
- CI/CD (GitHub Actions) → build/test
- Deploy (Vercel/Render/Railway)

## Flujo: Crear una tarea
1. Usuario abre Home y envía formulario con `title`.
2. Frontend llama `POST /api/todos` al backend.
3. Backend valida `title` y persiste en DB.
4. Backend responde con `201` y el todo creado.
5. Frontend actualiza lista con `GET /api/todos`.

## Tablas/Colecciones
- MySQL: tabla `todos(id PK, title, description, status, created_at, user_id)`
- MongoDB: colección `todos` con esquema equivalente
