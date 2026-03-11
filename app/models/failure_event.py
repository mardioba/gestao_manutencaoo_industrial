from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.core.database import Base

class FailureEvent(Base):
    __tablename__ = "failure_events"

    id = Column(Integer, primary_key=True, index=True)
    asset_id = Column(Integer, ForeignKey("assets.id"), nullable=False)
    
    failed_at = Column(DateTime(timezone=True), nullable=False)
    recovered_at = Column(DateTime(timezone=True), nullable=True)
    
    description = Column(String, nullable=True)
    
    # Associação opcional com uma OS corretiva gerada pela falha
    work_order_id = Column(Integer, ForeignKey("work_orders.id"), nullable=True)
    work_order = relationship("WorkOrder")

    asset = relationship("Asset")
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
