from fastapi import FastAPI
from app.db.database import engine, Base
from app.models import log, project, proxy, user
import uvicorn
from app.routers import user as user_router
from app.routers import auth as auth_router 
from app.core.config import settings
from app.core.redis import get_redis_client


# database session creation
Base.metadata.create_all(bind=engine)

# fastapi app creation
app = FastAPI(title="Proxy server API", version="1.0.0")

r = get_redis_client()

try:
    if r.ping():
        print("Connected to Redis!")
except Exception as e:
    print("redis :", e)


# attech routers to your app
app.include_router(user_router.router)
app.include_router(auth_router.router)


@app.get("/")
def home():
    return {"message": "server is running..."}


if __name__ == "__main__":
    uvicorn.run("main:app", host="localhost", port=8000, reload=True)




