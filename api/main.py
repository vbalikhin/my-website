from fastapi import FastAPI
import psycopg2
import os

app = FastAPI()

def get_conn():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "db"),
        dbname=os.getenv("DB_NAME", "appdb"),
        user=os.getenv("DB_USER", "appuser"),
        password=os.getenv("DB_PASSWORD", "changeme"),
    )

@app.get("/api/health")
def health():
    return {"status": "ok"}


@app.get("/api/users")
def users():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT id, name FROM test ORDER BY id")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return [{"id": r[0], "name": r[1]} for r in rows]
