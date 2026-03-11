from typing import List, Optional
from datetime import datetime, timedelta

def calculate_mtbf(total_calendar_hours: float, total_downtime_hours: float, num_failures: int) -> float:
    """
    Calcula o MTBF (Mean Time Between Failures).
    Consideramos, por padrão inicial, o tempo total de calendário menos o tempo de máquina parada.
    """
    if num_failures <= 0:
        return float('inf')  # Sem falhas = MTBF infinito (perfeito)
    
    uptime = total_calendar_hours - total_downtime_hours
    if uptime < 0:
        uptime = 0 # Prevenção contra dados inconsistentes
        
    return uptime / num_failures

def calculate_mttr(total_downtime_hours: float, num_failures: int) -> float:
    """
    Calcula o MTTR (Mean Time To Repair).
    """
    if num_failures <= 0:
        return 0.0
    return total_downtime_hours / num_failures

def calculate_availability(mtbf: float, mttr: float) -> float:
    """
    Calcula a Disponibilidade.
    """
    if mtbf == float('inf') and mttr == 0.0:
        return 1.0 # 100% disponivel
    if mtbf + mttr == 0:
        return 0.0
    return mtbf / (mtbf + mttr)

def calculate_backlog(open_orders_estimated_hours: float, available_technician_capacity_hours: float) -> float:
    """
    Calcula o Backlog em semanas (ou período equivalente à capacidade informada).
    Se capacity for semanal, retorna o backlog em semanas.
    """
    if available_technician_capacity_hours <= 0:
        return float('inf') if open_orders_estimated_hours > 0 else 0.0
    return open_orders_estimated_hours / available_technician_capacity_hours

def calculate_costs(technician_hours: float, technician_rate: float, material_costs: float) -> float:
    """
    Agrega custos de mão de obra e insumos.
    """
    labor_cost = technician_hours * technician_rate
    return labor_cost + material_costs
