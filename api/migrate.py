import os
import time
import psycopg2
from psycopg2 import OperationalError

DB_HOST = os.getenv("DB_HOST", "db")
DB_NAME = os.getenv("DB_NAME", "appdb")
DB_USER = os.getenv("DB_USER", "appuser")
DB_PASSWORD = os.getenv("DB_PASSWORD", "changeme")


def wait_for_db():
    """Ждём, пока Postgres реально начнёт принимать подключения."""
    for attempt in range(30):
        try:
            conn = psycopg2.connect(
                host=DB_HOST, dbname=DB_NAME, user=DB_USER, password=DB_PASSWORD
            )
            conn.close()
            print(f"✅ DB доступна (попытка {attempt + 1})")
            return
        except OperationalError as e:
            print(f"⏳ DB ещё не готова (попытка {attempt + 1}): {e}")
            time.sleep(2)
    raise RuntimeError("❌ Не дождались Postgres")


def run_migrations():
    conn = psycopg2.connect(
        host=DB_HOST, dbname=DB_NAME, user=DB_USER, password=DB_PASSWORD
    )
    conn.autocommit = True
    cur = conn.cursor()

    # 1. Таблица test (создаём, если нет)
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS test (
            id SERIAL PRIMARY KEY,
            name TEXT NOT NULL
        );
        """
    )
    print("✅ Таблица test готова")

    # 2. Колонка email (добавляем, если нет)
    cur.execute(
        """
        ALTER TABLE test
        ADD COLUMN IF NOT EXISTS email TEXT;
        """
    )
    print("✅ Колонка email готова")

    # 3. Начальные данные (только если таблица пуста)
    cur.execute("SELECT COUNT(*) FROM test;")
    count = cur.fetchone()[0]
    if count == 0:
        cur.execute(
            "INSERT INTO test (name, email) VALUES (%s, %s);",
            ("hello devops", "devops@example.com"),
        )
        print("✅ Вставлена начальная строка")
    else:
        print(f"ℹ️  В таблице уже {count} строк — seed пропущен")

    cur.close()
    conn.close()
    print("🎉 Миграции применены")


if __name__ == "__main__":
    wait_for_db()
    run_migrations()
