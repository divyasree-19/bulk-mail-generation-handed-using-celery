from fastapi import FastAPI
from app.db import init_db, close_db
from app.api.bulk_email.router import router

app = FastAPI(title="Bulk Email Processor")
app.include_router(router, prefix="/api")


@app.on_event("startup")
async def startup():
    await init_db()


@app.on_event("shutdown")
async def shutdown():
    await close_db()