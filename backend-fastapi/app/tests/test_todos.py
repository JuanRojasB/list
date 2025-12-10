import pytest
from httpx import AsyncClient
from app.main import app

@pytest.mark.asyncio
async def test_health():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        r = await ac.get("/health")
        assert r.status_code == 200

@pytest.mark.asyncio
async def test_crud():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        # list
        r = await ac.get("/api/todos/")
        assert r.status_code == 200
        # create
        r = await ac.post("/api/todos/", json={"title": "PyTest"})
        assert r.status_code == 201
        todo = r.json()
        tid = todo.get("id")
        assert tid
        # delete
        r = await ac.delete(f"/api/todos/{tid}")
        assert r.status_code in (200, 404)
