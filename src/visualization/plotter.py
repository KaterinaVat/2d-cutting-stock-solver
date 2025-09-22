import matplotlib.pyplot as plt
import matplotlib.patches as patches
from ..core.models import CuttingSolution


def visualize_solution(solution: CuttingSolution):
    
    sheets = solution.sheets
    
    if not sheets or all(len(sheet.pieces) == 0 for sheet in sheets):
        print("Нет данных для визуализации!")
        return
    

    plt.switch_backend('TkAgg') 

    if len(sheets) == 1:
        fig, axes = plt.subplots(1, 1, figsize=(10, 6))
        axes = [axes]
    elif len(sheets) <= 3:
        fig, axes = plt.subplots(1, len(sheets), figsize=(15, 5))
    else:
        rows = (len(sheets) + 2) // 3 
        fig, axes = plt.subplots(rows, 3, figsize=(15, 5 * rows))
        axes = axes.flatten()

 
    plt.subplots_adjust(wspace=0.3, hspace=0.3)

    for i, sheet in enumerate(sheets):
        if i >= len(axes): 
            break
            
        ax = axes[i]
        ax.clear() 
        

        ax.set_xlim(0, sheet.width)
        ax.set_ylim(0, sheet.height)
        ax.set_aspect('equal')
        ax.set_title(f'Лист {i+1} ({sheet.width}×{sheet.height})\n'
                    f'Деталей: {len(sheet.pieces)}', fontsize=12, pad=10)
        ax.set_xlabel('Ширина', fontsize=10)
        ax.set_ylabel('Высота', fontsize=10)
        ax.grid(True, alpha=0.3, linestyle='--')
        
        # Рамка листа
        ax.add_patch(patches.Rectangle(
            (0, 0), sheet.width, sheet.height,
            fill=False, edgecolor='black', linewidth=3
        ))

        # Добавляем детали
        for j, piece in enumerate(sheet.pieces):
            # Разные цвета для разных деталей
            color = plt.cm.tab10(j % 10)
            
            # Определяем размеры с учетом поворота
            if piece['rotated']:
                rect_width = piece['height']
                rect_height = piece['width']
            else:
                rect_width = piece['width']
                rect_height = piece['height']
            
            # Прямоугольник детали
            rect = patches.Rectangle(
                (piece['x'], piece['y']),
                rect_width,
                rect_height,
                facecolor=color,
                alpha=0.7,
                edgecolor='black',
                linewidth=1.5
            )
            ax.add_patch(rect)
            
            # Подпись детали
            label = f"{piece['width']}×{piece['height']}"
            if piece['rotated']:
                label += " ↗"
            
            ax.text(
                piece['x'] + rect_width / 2,
                piece['y'] + rect_height / 2,
                label, 
                ha='center', 
                va='center', 
                fontsize=9,
                weight='bold',
                bbox=dict(boxstyle="round,pad=0.2", facecolor="white", alpha=0.8)
            )
            
            # Координаты в углу
            ax.text(
                piece['x'] + 5,
                piece['y'] + rect_height - 5,
                f"({piece['x']},{piece['y']})", 
                ha='left', 
                va='top', 
                fontsize=7,
                color='darkred'
            )
    
    # Общий заголовок
    total_pieces = sum(len(sheet.pieces) for sheet in sheets)
    fig.suptitle(f'Решение раскроя: {len(sheets)} лист(а/ов), {total_pieces} детал(ей/и)', 
                fontsize=14, fontweight='bold')
    
    plt.tight_layout()
    plt.subplots_adjust(top=0.9) 



    plt.show()

