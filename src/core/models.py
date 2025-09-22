from dataclasses import dataclass
from typing import List, Tuple

@dataclass
class Piece:
    width: int
    height: int
    count: int
    rotated: bool = False

@dataclass
class Sheet:
    width: int
    height: int
    pieces: List[dict]
    free_rectangles: List[Tuple[int, int, int, int]]

@dataclass
class CuttingSolution:
    sheets: List[Sheet]
    total_waste: float
    utilization: float