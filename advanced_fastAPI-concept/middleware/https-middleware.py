from fastapi import FastAPI
from starlette.middleware.httpsredirect import HTTPSRedirectMiddleware # type: ignore

app=FastAPI()
app.add_middleware(
    HTTPSRedirectMiddleware
)