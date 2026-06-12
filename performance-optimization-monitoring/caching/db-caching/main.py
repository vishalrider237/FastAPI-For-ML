import pymysql
import redis
import json
import hashlib

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

redis_client = redis.Redis(
    host='localhost',
    port=6379,
    db=0,
    decode_responses=True
)
try:
    redis_client.ping()
    print("Redis Connected Successfully")
except Exception as e:
    print("Redis Connection Failed:", e)

# Establish MySQL Connection
def get_db_connection():
    conn = pymysql.connect(
        host='localhost',
        user='root',
        password='Vishal9743',
        database='fastapi_db',
        cursorclass=pymysql.cursors.DictCursor
    )
    return conn


# Setup Database
def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INT PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            age INT
        )
    """)

    cursor.execute("""
        INSERT IGNORE INTO users(id,name,age)
        VALUES (1,'Michael',45)
    """)

    cursor.execute("""
        INSERT IGNORE INTO users(id,name,age)
        VALUES (2,'Jim',35)
    """)

    cursor.execute("""
        INSERT IGNORE INTO users(id,name,age)
        VALUES (3,'Pam',25)
    """)

    conn.commit()
    conn.close()


init_db()


class UserQuery(BaseModel):
    user_id: int


def make_cache_key(user_id: int):
    raw = f"user:{user_id}"
    return hashlib.sha256(raw.encode()).hexdigest()


@app.post("/get-user")
def get_user(query: UserQuery):

    cache_key = make_cache_key(query.user_id)

    # Check Redis Cache
    cached_data = redis_client.get(cache_key)

    if cached_data:
        print("Serving from Redis Cache")
        return json.loads(cached_data)

    # Fetch From MySQL
    conn = get_db_connection()
    print('connection:',conn)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE id=%s",
        (query.user_id,)
    )

    row = cursor.fetchone()

    conn.close()

    if row is None:
        return {"message": "User not found"}

    result = {
        "id": row["id"],
        "name": row["name"],
        "age": row["age"]
    }

    # Cache for 1 hour
    redis_client.setex(
        cache_key,
        3600,
        json.dumps(result)
    )

    print("Fetched from MySQL and Cached")

    return result