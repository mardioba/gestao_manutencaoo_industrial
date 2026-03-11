from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Table
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.core.database import Base

# Tabela de associação para materiais consumidos na OS
work_order_material_association = Table(
    'work_order_materials',
    Base.metadata,
    Column('work_order_id', Integer, ForeignKey('work_orders.id'), primary_key=True),
    Column('material_id', Integer, ForeignKey('materials.id'), primary_key=True),
    Column('quantity', Integer, nullable=False, default=1) # Note: SQLAlchemy associações simples não mapeiam campos extras facilmente no padrão ORM, precisaremos de um modelo associativo se a quantidade for exigida. Vamos converter para um Model explícito.
)

class WorkOrderMaterial(Base):
    __tablename__ = 'work_order_material'
    work_order_id = Column(Integer, ForeignKey('work_orders.id'), primary_key=True)
    material_id = Column(Integer, ForeignKey('materials.id'), primary_key=True)
    quantity = Column(Integer, nullable=False, default=1)
    
    material = relationship("Material")

class WorkOrderTechnician(Base):
    __tablename__ = 'work_order_technician'
    work_order_id = Column(Integer, ForeignKey('work_orders.id'), primary_key=True)
    technician_id = Column(Integer, ForeignKey('technicians.id'), primary_key=True)
    hours_worked = Column(Float, nullable=False, default=0.0)
    
    technician = relationship("Technician")

class WorkOrder(Base):
    __tablename__ = "work_orders"

    id = Column(Integer, primary_key=True, index=True)
    asset_id = Column(Integer, ForeignKey("assets.id"), nullable=False)
    type = Column(String, nullable=False) # e.g., 'PREVENTIVA', 'CORRETIVA'
    status = Column(String, nullable=False, default="ABERTA") # 'ABERTA', 'EM_ANDAMENTO', 'ENCERRADA'
    description = Column(String, nullable=True)
    root_cause = Column(String, nullable=True)
    estimated_hours = Column(Float, nullable=False, default=0.0)
    
    opened_at = Column(DateTime(timezone=True), server_default=func.now())
    closed_at = Column(DateTime(timezone=True), nullable=True)

    # Relacionamentos
    asset = relationship("Asset")
    materials_used = relationship("WorkOrderMaterial", backref="work_order")
    technicians_assigned = relationship("WorkOrderTechnician", backref="work_order")
