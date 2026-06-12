from fastapi import FastAPI
from starlette.middleware.gzip import GZipMiddleware # type: ignore

app=FastAPI()
app.add_middleware(GZipMiddleware, minimum_size=1000)