import pytest
from app.services.kpi import calculate_mtbf, calculate_mttr, calculate_availability, calculate_backlog, calculate_costs

def test_calculate_mtbf():
    # 100h totais, 10h parada, 2 falhas => 90h uptime / 2 = 45h MTBF
    assert calculate_mtbf(100, 10, 2) == 45.0
    # Nenhuma falha
    assert calculate_mtbf(100, 0, 0) == float('inf')
    # Dados inconsistentes (parada maior que tempo total)
    assert calculate_mtbf(100, 150, 2) == 0.0

def test_calculate_mttr():
    # 10h parada, 2 falhas => 5h
    assert calculate_mttr(10, 2) == 5.0
    # 0 falhas
    assert calculate_mttr(0, 0) == 0.0

def test_calculate_availability():
    # MTBF 45, MTTR 5 => 45 / 50 = 0.9 (90%)
    assert calculate_availability(45, 5) == 0.9
    # Sistema perfeito
    assert calculate_availability(float('inf'), 0.0) == 1.0

def test_calculate_backlog():
    # 200h de OS abertas, capacidade 100h / semana = 2 semanas
    assert calculate_backlog(200, 100) == 2.0
    # Zero capacidade com OS abertas
    assert calculate_backlog(200, 0) == float('inf')

def test_calculate_costs():
    # 10h trabalhadas, 50/h + 200 de material = 500 + 200 = 700
    assert calculate_costs(10, 50, 200) == 700.0
