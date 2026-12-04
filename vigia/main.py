from fastapi import FastAPI

from vigia.routers import health

app = FastAPI(title="Vigía")


app.include_router(health.router)
