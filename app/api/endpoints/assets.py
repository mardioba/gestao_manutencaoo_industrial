from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List
from datetime import datetime

from app.core.database import get_db
from app.models.asset import Asset
from app.models.failure_event import FailureEvent
from app.schemas.schemas import AssetResponse, AssetKPI
from app.services.kpi import calculate_availability, calculate_mtbf, calculate_mttr

router = APIRouter()

@router.get("/", response_model=List[AssetResponse])
def get_assets(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    assets = db.query(Asset).offset(skip).limit(limit).all()
    return assets

@router.get("/dashboard", response_model=List[AssetKPI])
def get_dashboard(db: Session = Depends(get_db)):
    """
    Retorna o status atual dos ativos juntamente com seus KPIs (MTBF, MTTR, Disponibilidade).
    Simplificação MVP: Considera 720h totais de operação no mês para cálculo.
    """
    total_monthly_hours = 720.0
    assets = db.query(Asset).all()
    
    dashboard_data = []
    
    for asset in assets:
        # Busca histórico de falhas no banco
        failures = db.query(FailureEvent).filter(FailureEvent.asset_id == asset.id).all()
        num_failures = len(failures)
        
        # Simplificação MVP: Supor que cada falha teve 5 horas de downtime (ou somarias baseadas em failed_at e recovered_at)
        total_downtime = sum(
            [(f.recovered_at - f.failed_at).total_seconds() / 3600.0 if f.recovered_at else 0.0 for f in failures]
        )
        
        mtbf = calculate_mtbf(total_monthly_hours, total_downtime, num_failures)
        mttr = calculate_mttr(total_downtime, num_failures)
        availability = calculate_availability(mtbf, mttr)
        
        dashboard_data.append({
            "id": asset.id,
            "tag": asset.tag,
            "name": asset.name,
            "cost_center": asset.cost_center,
            "is_operating": asset.is_operating,
            "created_at": asset.created_at,
            "updated_at": asset.updated_at,
            "mtbf_hours": mtbf,
            "mttr_hours": mttr,
            "availability_ratio": availability
        })
        
    return dashboard_data
