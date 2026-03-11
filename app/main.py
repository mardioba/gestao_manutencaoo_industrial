from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.endpoints import assets, work_orders, history
from app.core.config import settings
from app.core.database import Base, engine

# Cria tabelas (apenas em ambiente de desenvolvimento inicial. Em produção: usar Alembic migrations)
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title=settings.PROJECT_NAME,
    description="API para Sistema de Gestão de Manutenção Industrial (MVP)",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(assets.router, prefix="/api/v1/assets", tags=["Assets & Dashboard"])
app.include_router(work_orders.router, prefix="/api/v1/work-orders", tags=["Work Orders"])
app.include_router(history.router, prefix="/api/v1/history", tags=["History"])

@app.get("/health")
def health_check():
    return {"status": "ok"}
