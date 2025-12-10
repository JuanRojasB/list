import os
import asyncio
from typing import Any, Dict
import pymysql
from motor.motor_asyncio import AsyncIOMotorClient

class MemoryStore:
    def __init__(self):
        self.data: list[Dict[str, Any]] = []
    async def list(self):
        return list(reversed(self.data))
    async def create(self, t):
        t["id"] = os.urandom(6).hex()
        self.data.append(t)
        return t
    async def update(self, id, t):
        for i, itm in enumerate(self.data):
            if str(itm.get("id")) == str(id):
                self.data[i] = {**itm, **t}
                return self.data[i]
        return None
    async def delete(self, id):
        before = len(self.data)
        self.data = [x for x in self.data if str(x.get("id")) != str(id)]
        return len(self.data) < before

_model = MemoryStore()

async def connect_db():
    global _model
    t = (os.getenv("DATABASE_TYPE") or "").lower()
    try:
        if t == "mysql" and os.getenv("DATABASE_URL"):
            # Minimal synchronous MySQL usage via PyMySQL; wrap with asyncio.to_thread
            conn = pymysql.connect(host=os.getenv("DB_HOST"), user=os.getenv("DB_USER"), password=os.getenv("DB_PASS"), database=os.getenv("DB_NAME")) if not os.getenv("DATABASE_URL") else pymysql.connect()
            async def list_mysql():
                def _work():
                    with conn.cursor() as cur:
                        cur.execute("CREATE TABLE IF NOT EXISTS todos(id INT AUTO_INCREMENT PRIMARY KEY, title VARCHAR(255) NOT NULL, description TEXT, status VARCHAR(20) DEFAULT 'pending', created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)")
                        cur.execute("SELECT id, title, description, status, created_at FROM todos ORDER BY id DESC")
                        return [dict(zip(["id","title","description","status","created_at"], row)) for row in cur.fetchall()]
                return await asyncio.to_thread(_work)
            async def create_mysql(t):
                def _work():
                    with conn.cursor() as cur:
                        cur.execute("INSERT INTO todos(title, description, status) VALUES(%s,%s,%s)", (t["title"], t["description"], t["status"]))
                        conn.commit()
                        cur.execute("SELECT id, title, description, status, created_at FROM todos ORDER BY id DESC LIMIT 1")
                        r = cur.fetchone()
                        return dict(zip(["id","title","description","status","created_at"], r))
                return await asyncio.to_thread(_work)
            async def update_mysql(id, t):
                def _work():
                    with conn.cursor() as cur:
                        cur.execute("SELECT id, title, description, status FROM todos WHERE id=%s", (id,))
                        r = cur.fetchone()
                        if not r: return None
                        cur.execute("UPDATE todos SET title=%s, description=%s, status=%s WHERE id=%s", (t.get("title", r[1]), t.get("description", r[2]), t.get("status", r[3]), id))
                        conn.commit()
                        cur.execute("SELECT id, title, description, status, created_at FROM todos WHERE id=%s", (id,))
                        r2 = cur.fetchone()
                        return dict(zip(["id","title","description","status","created_at"], r2))
                return await asyncio.to_thread(_work)
            async def delete_mysql(id):
                def _work():
                    with conn.cursor() as cur:
                        cur.execute("DELETE FROM todos WHERE id=%s", (id,))
                        conn.commit()
                        return cur.rowcount > 0
                return await asyncio.to_thread(_work)
            _model = type("MySQLModel", (), {"list": list_mysql, "create": create_mysql, "update": update_mysql, "delete": delete_mysql})()
        elif t == "mongodb" and os.getenv("MONGODB_URI"):
            client = AsyncIOMotorClient(os.getenv("MONGODB_URI"))
            db = client.get_default_database()
            col = db.get_collection("todos")
            async def list_mongo():
                cur = col.find({})
                items = []
                async for d in cur:
                    d["id"] = str(d.pop("_id"))
                    items.append(d)
                return list(reversed(items))
            async def create_mongo(t):
                res = await col.insert_one(t)
                doc = await col.find_one({"_id": res.inserted_id})
                doc["id"] = str(doc.pop("_id"))
                return doc
            async def update_mongo(id, t):
                from bson import ObjectId
                try:
                    oid = ObjectId(id)
                except Exception:
                    return None
                await col.update_one({"_id": oid}, {"$set": t})
                doc = await col.find_one({"_id": oid})
                if not doc: return None
                doc["id"] = str(doc.pop("_id"))
                return doc
            async def delete_mongo(id):
                from bson import ObjectId
                try:
                    oid = ObjectId(id)
                except Exception:
                    return False
                res = await col.delete_one({"_id": oid})
                return res.deleted_count > 0
            _model = type("MongoModel", (), {"list": list_mongo, "create": create_mongo, "update": update_mongo, "delete": delete_mongo})()
        else:
            _model = MemoryStore()
    except Exception:
        _model = MemoryStore()

async def get_model():
    return _model
