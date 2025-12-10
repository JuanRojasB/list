# API

Base URL: `${VITE_API_URL}`

## Endpoints
- GET `/api/todos` → lista todos
- POST `/api/todos` → crea todo {title, description}
- PUT `/api/todos/:id` → actualiza {title?, description?, status?}
- DELETE `/api/todos/:id` → elimina

## Respuestas
- 200: OK
- 201: Creado
- 400: Error de validación (title requerido)
- 404: No encontrado

## OpenAPI (FastAPI)
Al correr FastAPI: `/docs` (Swagger) y `/openapi.json` disponibles automáticamente.
