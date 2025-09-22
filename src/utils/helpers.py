from typing import List, Dict
from ..core.models import Piece, CuttingSolution

def calculate_waste(solution: CuttingSolution) -> float:
    """Рассчитывает общие отходы"""
    total_waste = 0
    for sheet in solution.sheets:
        sheet_area = sheet.width * sheet.height
        used_area = sum(p['width'] * p['height'] for p in sheet.pieces)
        total_waste += sheet_area - used_area
    return total_waste

def calculate_utilization(solution: CuttingSolution) -> float:
    """Рассчитывает использование материала"""
    total_area = 0
    used_area = 0
    
    for sheet in solution.sheets:
        total_area += sheet.width * sheet.height
        used_area += sum(p['width'] * p['height'] for p in sheet.pieces)
    
    return used_area / total_area if total_area > 0 else 0

def dict_to_pieces(data: List[Dict]) -> List[Piece]:
    """Конвертирует словари в объекты Piece"""
    return [Piece(**item) for item in data]