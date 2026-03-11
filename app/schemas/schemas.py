from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class AssetBase(BaseModel):
    tag: str
    name: str
    cost_center: Optional[str] = None
    is_operating: bool = True

class AssetCreate(AssetBase):
    pass

class AssetResponse(AssetBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True

class AssetKPI(AssetResponse):
    mtbf_hours: float
    mttr_hours: float
    availability_ratio: float

class WorkOrderCreate(BaseModel):
    asset_id: int
    type: str
    description: Optional[str] = None
    estimated_hours: float

class WorkOrderAssignTechnician(BaseModel):
    technician_id: int
    hours_worked: float

class WorkOrderUseMaterial(BaseModel):
    material_id: int
    quantity: int

class WorkOrderClose(BaseModel):
    root_cause: str

class WorkOrderResponse(BaseModel):
    id: int
    asset_id: int
    type: str
    status: str
    description: Optional[str] = None
    root_cause: Optional[str] = None
    estimated_hours: float
    opened_at: datetime
    closed_at: Optional[datetime] = None

    class Config:
        from_attributes = True
