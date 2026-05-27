"""
Módulo presentation/widgets: tree_viewer

Panel para visualizar el árbol de Huffman.

Autor: Huffman Compressor PRO
Licencia: MIT
"""

import tkinter as tk
from tkinter import ttk
from domain.huffman_tree import HuffmanTree
from visualization.tree_visualizer import TreeVisualizer


class TreeViewerPanel(ttk.Frame):
    """Panel que visualiza el árbol de Huffman."""
    
    def __init__(self, parent, **kwargs):
        """
        Inicializa el panel de visualización del árbol.
        
        Args:
            parent: Widget padre
        """
        super().__init__(parent, **kwargs)
        
        self.tree = None
        self.visualizer = None
        
        self._create_widgets()
    
    def _create_widgets(self) -> None:
        """Crea los widgets del panel."""
        # Frame del canvas
        canvas_frame = ttk.Frame(self)
        canvas_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Canvas para dibujar
        self.canvas = tk.Canvas(
            canvas_frame,
            bg="white",
            highlightthickness=1,
            highlightbackground="#BDC3C7"
        )
        self.canvas.pack(fill=tk.BOTH, expand=True)
        
        # Frame de información
        info_frame = ttk.Frame(self)
        info_frame.pack(fill=tk.X, padx=10, pady=5)
        
        ttk.Label(
            info_frame,
            text="Verde: caracteres | Azul: nodos internos | Números: frecuencias",
            font=("Arial", 9)
        ).pack(side=tk.LEFT)
    
    def update_tree(self, tree: HuffmanTree) -> None:
        """
        Actualiza el árbol mostrado.
        
        Args:
            tree: Nuevo árbol de Huffman
        """
        self.tree = tree
        self.visualizer = TreeVisualizer(self.canvas, tree)
        self.visualizer.draw()
    
    def clear(self) -> None:
        """Limpia el canvas."""
        self.canvas.delete("all")
        self.canvas.create_text(
            self.canvas.winfo_width() // 2,
            self.canvas.winfo_height() // 2,
            text="No hay árbol para mostrar",
            font=("Arial", 12),
            fill="#7F8C8D"
        )
