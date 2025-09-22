import matplotlib.pyplot as plt
import matplotlib.patches as patches

def sorted_pieces_by_size(pieces):
    return sorted(pieces, key=lambda p: p['width'] * p['height'], reverse=True)

def place_piece(sheet, piece, x, y, rotated):
    width = piece['height'] if rotated else piece['width']
    height = piece['width'] if rotated else piece['height']

    sheet['pieces'].append({
        'width': piece['width'],
        'height': piece['height'],
        'x': x,
        'y': y,
        'rotated': rotated
    })

    new_free_rectangles = []  
    for free_rect in sheet['free_rectangles']:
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
    
    sheet['free_rectangles'] = merge_rectangles(new_free_rectangles)  

def merge_rectangles(rectangles):
    if not rectangles:
        return []
    return rectangles

def try_place_piece(sheet, piece):
    best_position = None
    best_rotation = False
    best_fit = float('inf')

    for free_rect in sheet['free_rectangles']:
        x, y, rect_width, rect_height = free_rect
        
        if piece['width'] <= rect_width and piece['height'] <= rect_height:  
            waste = (rect_width - piece['width']) + (rect_height - piece['height'])
            if waste < best_fit:
                best_fit = waste
                best_position = (x, y)
                best_rotation = False
        
        if piece['height'] <= rect_width and piece['width'] <= rect_height:
            waste = (rect_width - piece['height']) + (rect_height - piece['width'])
            if waste < best_fit:
                best_fit = waste    
                best_position = (x, y)
                best_rotation = True
    
    if best_position:
        place_piece(sheet, piece, best_position[0], best_position[1], best_rotation)
        return True
    
    return False

def optimize_cutting(sheet_width, sheet_height, pieces):
    sorted_pieces = sorted_pieces_by_size(pieces)

    sheets = [{
        'width': sheet_width,
        'height': sheet_height,
        'pieces': [],
        'free_rectangles': [(0, 0, sheet_width, sheet_height)]
    }]

    for piece in sorted_pieces:
        for _ in range(piece['count']):
            placed = False

            for sheet in sheets:
                if try_place_piece(sheet, piece):
                    placed = True
                    break
            
            if not placed:
                new_sheet = {
                    'width': sheet_width,  
                    'height': sheet_height,  
                    'pieces': [],
                    'free_rectangles': [(0, 0, sheet_width, sheet_height)]
                }
                try_place_piece(new_sheet, piece)
                sheets.append(new_sheet)
    
    return sheets

def visualize_solution(sheets):
    if not sheets or all(len(sheet['pieces']) == 0 for sheet in sheets):
        print("Нет данных для визуализации!")
        return
    
    fig, axes = plt.subplots(1, len(sheets), figsize=(15, 5))
    if len(sheets) == 1:
        axes = [axes]

    for i, sheet in enumerate(sheets):
        ax = axes[i]
        ax.set_xlim(0, sheet['width'])
        ax.set_ylim(0, sheet['height'])
        ax.set_aspect('equal')
        ax.set_title(f'Лист {i+1}')
        

        ax.add_patch(patches.Rectangle(
            (0, 0), sheet['width'], sheet['height'],
            fill=False, edgecolor='black', linewidth=2
        ))


        for piece in sheet['pieces']:
            color = plt.cm.tab10(i % 10)
            rect_width = piece['height'] if piece['rotated'] else piece['width']
            rect_height = piece['width'] if piece['rotated'] else piece['height']
            
            ax.add_patch(patches.Rectangle(
                (piece['x'], piece['y']),
                rect_width,
                rect_height,
                facecolor=color,
                alpha=0.7,
                edgecolor='black'
            ))
            
            label = f"{piece['width']}x{piece['height']}"
            if piece['rotated']: 
                label += "R"
            
            ax.text(
                piece['x'] + rect_width / 2,
                piece['y'] + rect_height / 2,
                label, 
                ha='center', 
                va='center', 
                fontsize=8
            )
    
    plt.tight_layout()
    plt.show()

def main():
    sheet_width = 2000
    sheet_height = 1000

    pieces = [
        {'width': 500, 'height': 300, 'count': 10},
        {'width': 200, 'height': 400, 'count': 15},
        {'width': 600, 'height': 250, 'count': 8},
    ]

    result = optimize_cutting(sheet_width, sheet_height, pieces)
    
    
    visualize_solution(result)

if __name__ == "__main__":
    main()