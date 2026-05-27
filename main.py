"""
Huffman Compressor PRO - Punto de entrada

Aplicación de escritorio para compresión de datos usando el algoritmo de Huffman.

Características:
- Compresión/descompresión de archivos .txt
- Visualización del árbol de Huffman
- Estadísticas detalladas de compresión
- Interfaz gráfica moderna con Tkinter

Autor: Software Engineering Team
Licencia: MIT
Versión: 1.0.0
"""

import tkinter as tk
import sys
import traceback
from pathlib import Path

# Asegurar que los módulos del proyecto estén en el path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from presentation.main_window import MainWindow


def main():
    """Función principal que inicia la aplicación."""
    try:
        root = tk.Tk()
        app = MainWindow(root)
        app.run()
    
    except Exception as e:
        print(f"Error fatal al iniciar la aplicación:")
        print(f"  {type(e).__name__}: {str(e)}")
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
