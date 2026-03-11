from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime
from typing import List

from app.core.database import get_db
from app.models.work_order import WorkOrder, WorkOrderTechnician, WorkOrderMaterial
from app.models.asset import Asset
from app.models.failure_event import FailureEvent
from app.schemas.schemas import (
    WorkOrderCreate, WorkOrderResponse, WorkOrderAssignTechnician,
    WorkOrderClose, WorkOrderUseMaterial
)

router = APIRouter()

@router.post("/", response_model=WorkOrderResponse)
def create_work_order(wo_in: WorkOrderCreate, db: Session = Depends(get_db)):
    # Valida asset
    asset = db.query(Asset).filter(Asset.id == wo_in.asset_id).first()
    if not asset:
        raise HTTPException(status_code=404, detail="Asset not found")
        
    wo = WorkOrder(**wo_in.dict())
    db.add(wo)
    
    # Se for corretiva, marca o ativo como parado (is_operating = False) e cria Evento de Falha
    if wo.type.upper() == 'CORRETIVA':
        asset.is_operating = False
        fe = FailureEvent(asset_id=asset.id, failed_at=datetime.utcnow(), description=wo.description)
        db.add(fe)
        # Flush para ter o ID do Work Order no commit se necessário
        
    db.commit()
    db.refresh(wo)
    return wo

@router.put("/{wo_id}/assign-technician")
def assign_technician(wo_id: int, req: WorkOrderAssignTechnician, db: Session = Depends(get_db)):
    wo = db.query(WorkOrder).filter(WorkOrder.id == wo_id).first()
    if not wo:
        raise HTTPException(status_code=404, detail="Work Order not found")
        
    assignment = WorkOrderTechnician(
        work_order_id=wo.id,
        technician_id=req.technician_id,
        hours_worked=req.hours_worked
    )
    db.add(assignment)
    db.commit()
    return {"message": "Technician assigned"}

@router.put("/{wo_id}/close", response_model=WorkOrderResponse)
def close_work_order(wo_id: int, req: WorkOrderClose, db: Session = Depends(get_db)):
    wo = db.query(WorkOrder).filter(WorkOrder.id == wo_id).first()
    if not wo:
        raise HTTPException(status_code=404, detail="Work Order not found")
    
    if wo.status == "ENCERRADA":
        raise HTTPException(status_code=400, detail="Work Order already closed")
        
    wo.status = "ENCERRADA"
    wo.closed_at = datetime.utcnow()
    wo.root_cause = req.root_cause
    
    # Retorna o status do ativo para operação
    asset = db.query(Asset).filter(Asset.id == wo.asset_id).first()
    if asset:
        asset.is_operating = True
        
        # Fecha evento de falha pendente associado
        if wo.type.upper() == 'CORRETIVA':
            fe = db.query(FailureEvent).filter(
                FailureEvent.asset_id == asset.id, 
                FailureEvent.recovered_at == None
            ).order_by(FailureEvent.failed_at.desc()).first()
            if fe:
                fe.recovered_at = datetime.utcnow()
                fe.work_order_id = wo.id

    db.commit()
    db.refresh(wo)
    return wo
