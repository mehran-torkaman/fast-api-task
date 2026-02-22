from fastapi import FastAPI, HTTPException
import redis, os

app = FastAPI()

REDIS_HOST = os.getenv("REDIS_HOST", "redis")
REDIS_PORT = int(os.getenv("REDIS_PORT", 6379))
REDIS_DB   = int(os.getenv("REDIS_DB", 0))

redis_client = redis.Redis(
        host=REDIS_HOST, 
        port=REDIS_PORT, 
        db=REDIS_DB
)

@app.get("/{key}")
def read_root(key: str):
  value = redis_client.get(key)
  if value is None:
    raise HTTPException(status_code=404, detail="Key not found")
  return {"message": value.decode()}

@app.post("/write/{key}")
def write_to_redis(key: str, value: str):
  redis_client.set(key, value)
  return {"message": f"Key '{key}' set to '{value}'"}
