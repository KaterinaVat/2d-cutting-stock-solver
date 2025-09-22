from typing import List, Dict
from .models import Piece, Sheet, CuttingSolution

def sorted_pieces_by_size(pieces: List[Piece]) -> List[Piece]:
    return sorted(pieces, key=lambda p: p.width * p.height, reverse=True)

def place_piece(sheet: Sheet, piece: Piece, x: int, y: int, rotated: bool):
    width = piece.height if rotated else piece.width
    height = piece.width if rotated else piece.height

    sheet.pieces.append({
        'width': piece.width,
        'height': piece.height,
        'x': x,
        'y': y,
        'rotated': rotated
    })

    new_free_rectangles = []
    for free_rect in sheet.free_rectangles:
        fx, fy, fw, fh = free_rect
        if not (x < fx + fw and x + width > fx and y < fy + fh and y + height > fy):
            new_free_rectangles.append(free_rect)
            continue
        if x > fx:
            new_free_rectangles.append((fx, fy, x - fx, fh))
        if x + width < fx + fw:
            new_free_rectangles.append((x + width, fy, fx + fw - (x + width), fh))
        if y > fy:
            new_free_rectangles.append((fx, fy, fw, y - fy))
        if y + height < fy + fh:
            new_free_rectangles.append((fx, y + height, fw, fy + fh - (y + height)))
    
    sheet.free_rectangles = merge_rectangles(new_free_rectangles)

def merge_rectangles(rectangles):
    if not rectangles:
        return []
    return rectangles

def try_place_piece(sheet: Sheet, piece: Piece) -> bool:
    best_position = None
    best_rotation = False
    best_fit = float('inf')

    for free_rect in sheet.free_rectangles:
        x, y, rect_width, rect_height = free_rect
        
        if piece.width <= rect_width and piece.height <= rect_height:
            waste = (rect_width - piece.width) + (rect_height - piece.height)
            if waste < best_fit:
                best_fit = waste
                best_position = (x, y)
                best_rotation = False
        
        if piece.height <= rect_width and piece.width <= rect_height:
            waste = (rect_width - piece.height) + (rect_height - piece.width)
            if waste < best_fit:
                best_fit = waste    
                best_position = (x, y)
                best_rotation = True
    
    if best_position:
        place_piece(sheet, piece, best_position[0], best_position[1], best_rotation)
        return True
    
    return False

def optimize_cutting(sheet_width: int, sheet_height: int, pieces: List[Piece]) -> CuttingSolution:
    sorted_pieces = sorted_pieces_by_size(pieces)

    sheets = [Sheet(sheet_width, sheet_height, [], [(0, 0, sheet_width, sheet_height)])]

    for piece in sorted_pieces:
        for _ in range(piece.count):
            placed = False

            for sheet in sheets:
                if try_place_piece(sheet, piece):
                    placed = True
                    break
            
            if not placed:
                new_sheet = Sheet(sheet_width, sheet_height, [], [(0, 0, sheet_width, sheet_height)])
                try_place_piece(new_sheet, piece)
                sheets.append(new_sheet)
    
    return CuttingSolution(sheets, 0, 0)  