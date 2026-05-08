from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from core.config import settings
from db.database import init_db
from api.routes import heart, diabetes, alzheimers, parkinsons, history


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.VERSION,
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(heart.router,       prefix="/api/heart",       tags=["Heart"])
app.include_router(diabetes.router,    prefix="/api/diabetes",    tags=["Diabetes"])
app.include_router(alzheimers.router,  prefix="/api/alzheimers",  tags=["Alzheimers"])
app.include_router(parkinsons.router,  prefix="/api/parkinsons",  tags=["Parkinsons"])
app.include_router(history.router,     prefix="/api/history",     tags=["History"])

@app.get("/api/health")
async def health(): return {"status": "ok", "service": settings.APP_NAME, "version": settings.VERSION}
