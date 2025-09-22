#!/usr/bin/env python3
import os
import shutil
import PyInstaller.__main__
from pathlib import Path

def build_app():
    print("🔨 Сборка Cutting Optimizer GUI...")
    
    # Очистка предыдущих сборок
    for folder in ['build', 'dist']:
        if os.path.exists(folder):
            shutil.rmtree(folder)
    
    # Создание папки results если не существует
    Path('results').mkdir(exist_ok=True)
    
    # Определяем разделитель пути для текущей ОС
    path_sep = ';' if os.name == 'nt' else ':'
    
    # Параметры сборки
    args = [
        'advanced_gui.py',  # Теперь в корне!
        '--onefile',
        '--windowed',
        '--name=CuttingOptimizer_2d',
        f'--add-data=src/core{path_sep}core',
        f'--add-data=src/utils{path_sep}utils',
        f'--add-data=src/visualization{path_sep}visualization',
        f'--add-data=results{path_sep}results',
        '--hidden-import=matplotlib.backends.backend_tkagg',
        '--hidden-import=matplotlib.backends.backend_qt5agg',
        '--hidden-import=src.core',
        '--hidden-import=src.utils',
        '--hidden-import=src.visualization',
        '--clean',
        '--noconfirm'
    ]
    
    PyInstaller.__main__.run(args)
    
    print("✅ Сборка завершена! EXE файл в папке 'dist/'")

if __name__ == "__main__":
    build_app()