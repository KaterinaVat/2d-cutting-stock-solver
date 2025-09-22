import flet as ft
import matplotlib.pyplot as plt
from main import optimize_cutting, dict_to_pieces, visualize_solution

def main(page: ft.Page):
    page.title = '2d раскрой материала'
    page.padding = 20
    page.scroll = "adaptive"
    page.theme = ft.Theme(color_scheme_seed=ft.Colors.YELLOW)
    
    sheet_width = ft.TextField(label='Ширина листа(мм)', value="2000", width=200)
    sheet_height = ft.TextField(label="Высота листа (мм)", value="1000", width=200)
    
    pieces_container = ft.Column()
    results_container = ft.Column()

    def add_piece_row(e=None):
        row = ft.Row([
            ft.TextField(label="Ширина (мм)", width=180, keyboard_type=ft.KeyboardType.NUMBER),
            ft.TextField(label="Высота (мм)", width=180, keyboard_type=ft.KeyboardType.NUMBER),
            ft.TextField(label="Количество", width=180, value="1", keyboard_type=ft.KeyboardType.NUMBER),
            ft.IconButton(
                icon=ft.Icons.DELETE,
                icon_color=ft.Colors.RED,
                tooltip="Удалить эту деталь",
                on_click=lambda e: remove_piece_row(row)
            )
        ], spacing=10)

        pieces_container.controls.append(row)
        page.update()

    def remove_piece_row(row_to_remove):
        pieces_container.controls.remove(row_to_remove)
        page.update()

    def calculate(e):
        try:
            width = int(sheet_width.value)
            height = int(sheet_height.value)
            
            if width <= 0 or height <= 0:
                raise ValueError("Размеры листа должны быть положительными числами")
            
            pieces = []

            for row in pieces_container.controls:
                width_input, height_input, count_input, _ = row.controls

                if not width_input.value or not height_input.value or not count_input.value:
                    continue

                piece_width = int(width_input.value)
                piece_height = int(height_input.value)
                count = int(count_input.value)

                if piece_width <= 0 or piece_height <= 0 or count <= 0:
                    continue

                pieces.append({
                    'width': piece_width,
                    "height": piece_height,
                    "count": count
                })
            
            if not pieces:
                raise ValueError("Добавьте хотя бы одну деталь")

            piece_objects = dict_to_pieces(pieces)
            

            solution = optimize_cutting(width, height, piece_objects)
            
            visualize_solution(solution)
            
        except ValueError as ve:
            page.snack_bar = ft.SnackBar(ft.Text(f"Ошибка: {ve}"))
            page.snack_bar.open = True
            page.update()
        except Exception as ex:
            page.snack_bar = ft.SnackBar(ft.Text(f"Ошибка расчета: {ex}"))
            page.snack_bar.open = True
            page.update()

        page.update()

    def clear_all(e):
        sheet_width.value = "2000"
        sheet_height.value = "1000"
        pieces_container.controls.clear()
        results_container.controls.clear()
        page.update()
        
  
        add_piece_row()


    page.add(
        
        ft.Row([
            ft.Text("2D Оптимизация раскроя материала", 
               size=24, weight=ft.FontWeight.BOLD),
            sheet_width,
            sheet_height
        ], spacing=20),
        
        
        ft.Text("Детали для раскроя:", size=20, weight=ft.FontWeight.BOLD),
        
  
        pieces_container,
        

        ft.Row([
             ft.ElevatedButton(
                "Добавить деталь",
                icon=ft.Icons.ADD,
                on_click=add_piece_row
            ), 
            ft.ElevatedButton(
                "Рассчитать",
               # icon=ft.Icons.CALCULATE,
                on_click=calculate,
                # style=ft.ButtonStyle(
                #     bgcolor=ft.Colors.GREEN,
                #     color=ft.Colors.WHITE
                # ),
                width=150
            ),
            ft.ElevatedButton(
                "Очистить все",
               # icon=ft.Icons.CLEAR,
                on_click=clear_all,
                # style=ft.ButtonStyle(
                #     bgcolor=ft.Colors.RED,
                #     color=ft.Colors.WHITE
                # ),
                width=150
            )
        ], spacing=20, alignment=ft.MainAxisAlignment.CENTER),

    )

    add_piece_row()

if __name__ == "__main__":
    ft.app(target=main)