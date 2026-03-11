from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.core.database import get_db
from app.models.asset import Asset
from app.models.work_order import WorkOrder
from app.models.failure_event import FailureEvent
from app.schemas.schemas import WorkOrderResponse

router = APIRouter()

@router.get("/asset/{tag}")
def get_history_by_tag(tag: str, db: Session = Depends(get_db)):
    asset = db.query(Asset).filter(Asset.tag == tag).first()
    if not asset:
        raise HTTPException(status_code=404, detail="Asset not found")
        
    # Busca OS
    work_orders = db.query(WorkOrder).filter(WorkOrder.asset_id == asset.id).order_by(WorkOrder.opened_at.desc()).all()
    
    return {
        "asset": {"id": asset.id, "tag": asset.tag, "name": asset.name},
        "work_orders": work_orders
    }
