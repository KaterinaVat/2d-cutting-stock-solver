import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.core.models import Piece
from src.core.cutter import optimize_cutting
from src.visualization.plotter import visualize_solution
from src.utils.helpers import calculate_waste, calculate_utilization, dict_to_pieces

def main():

    sheet_width = 2000
    sheet_height = 1000

    pieces_data = [
        {'width': 500, 'height': 300, 'count': 10},
        {'width': 200, 'height': 400, 'count': 15},
        {'width': 600, 'height': 250, 'count': 8},
    ]


    pieces = dict_to_pieces(pieces_data)
    solution = optimize_cutting(sheet_width, sheet_height, pieces)
    
    solution.total_waste = calculate_waste(solution)
    solution.utilization = calculate_utilization(solution)

 
    visualize_solution(solution)

if __name__ == "__main__":
    main()