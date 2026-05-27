"""
Módulo presentation: main_window

Ventana principal de la aplicación.

Autor: Huffman Compressor PRO
Licencia: MIT
"""

import tkinter as tk
from tkinter import ttk
from presentation.styles import configure_styles
from presentation.widgets import (
    CompressionTab,
    DecompressionTab,
    StatisticsPanel,
    TreeViewerPanel,
)
from utils.constants import (
    APP_NAME,
    APP_VERSION,
    WINDOW_WIDTH,
    WINDOW_HEIGHT,
    WINDOW_MIN_WIDTH,
    WINDOW_MIN_HEIGHT,
    COLOR_PRIMARY,
)


class MainWindow:
    """Ventana principal de la aplicación Huffman Compressor PRO."""
    
    def __init__(self, root: tk.Tk):
        """
        Inicializa la ventana principal.
        
        Args:
            root: Ventana raíz de Tkinter
        """
        self.root = root
        self.root.title(f"{APP_NAME} v{APP_VERSION}")
        self.root.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
        self.root.minsize(WINDOW_MIN_WIDTH, WINDOW_MIN_HEIGHT)
        
        # Configurar estilos
        configure_styles()
        
        # Variables para almacenar estado
        self.current_tree = None
        self.current_codes = None
        self.current_frequencies = None
        self.current_stats = None
        self.current_original_text = None
        self.current_compressed_bits = None
        
        # Crear widgets
        self._create_widgets()
        
        # Configurar peso de filas/columnas
        self.root.rowconfigure(1, weight=1)
        self.root.columnconfigure(0, weight=1)
    
    def _create_widgets(self) -> None:
        """Crea todos los widgets de la ventana."""
        # === HEADER ===
        self._create_header()
        
        # === CONTENIDO PRINCIPAL ===
        main_frame = ttk.Frame(self.root)
        main_frame.grid(row=1, column=0, sticky="nsew", padx=0, pady=0)
        main_frame.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        
        # Notebook (pestañas)
        notebook = ttk.Notebook(main_frame)
        notebook.pack(fill=tk.BOTH, expand=True, padx=0, pady=0)
        
        # === PESTAÑA 1: COMPRESIÓN ===
        compression_frame = ttk.Frame(notebook)
        notebook.add(compression_frame, text="📦 Compresión")
        
        self.compression_tab = CompressionTab(
            compression_frame,
            on_compress_callback=self._on_compression_complete
        )
        self.compression_tab.pack(fill=tk.BOTH, expand=True)
        
        # === PESTAÑA 2: DESCOMPRESIÓN ===
        decompression_frame = ttk.Frame(notebook)
        notebook.add(decompression_frame, text="🔓 Descompresión")
        
        self.decompression_tab = DecompressionTab(decompression_frame)
        self.decompression_tab.pack(fill=tk.BOTH, expand=True)
        
        # === PESTAÑA 3: ESTADÍSTICAS ===
        stats_frame = ttk.Frame(notebook)
        notebook.add(stats_frame, text="📊 Estadísticas")
        
        self.statistics_panel = StatisticsPanel(stats_frame)
        self.statistics_panel.pack(fill=tk.BOTH, expand=True)
        
        # === PESTAÑA 4: VISUALIZACIÓN ===
        tree_frame = ttk.Frame(notebook)
        notebook.add(tree_frame, text="🌳 Árbol de Huffman")
        
        self.tree_viewer = TreeViewerPanel(tree_frame)
        self.tree_viewer.pack(fill=tk.BOTH, expand=True)
        
        # === FOOTER ===
        self._create_footer()
    
    def _create_header(self) -> None:
        """Crea el header de la aplicación."""
        header_frame = ttk.Frame(self.root)
        header_frame.grid(row=0, column=0, sticky="ew", padx=0, pady=0)
        header_frame.config(relief=tk.SUNKEN, borderwidth=1)
        
        # Título
        title_label = ttk.Label(
            header_frame,
            text="Huffman Compressor PRO",
            font=("Arial", 16, "bold"),
            foreground=COLOR_PRIMARY
        )
        title_label.pack(side=tk.LEFT, padx=15, pady=10)
        
        # Subtítulo
        subtitle_label = ttk.Label(
            header_frame,
            text="Compresión de datos mediante algoritmo de Huffman",
            font=("Arial", 9),
            foreground="#7F8C8D"
        )
        subtitle_label.pack(side=tk.LEFT, padx=15)
    
    def _create_footer(self) -> None:
        """Crea el footer de la aplicación."""
        footer_frame = ttk.Frame(self.root)
        footer_frame.grid(row=2, column=0, sticky="ew", padx=0, pady=0)
        footer_frame.config(relief=tk.SUNKEN, borderwidth=1)
        
        # Información de versión
        version_label = ttk.Label(
            footer_frame,
            text=f"v{APP_VERSION} | Algoritmo de Huffman optimizado | Python 3.8+",
            font=("Arial", 8),
            foreground="#95A5A6"
        )
        version_label.pack(side=tk.LEFT, padx=15, pady=8)
    
    def _on_compression_complete(
        self,
        tree,
        codes,
        frequencies,
        stats,
        original_text,
        compressed_bits
    ) -> None:
        """
        Callback cuando se completa una compresión.
        
        Actualiza todas las vistas con los nuevos datos.
        
        Args:
            tree: Árbol de Huffman generado
            codes: Tabla de códigos
            frequencies: Tabla de frecuencias
            stats: Estadísticas de compresión
            original_text: Texto original
            compressed_bits: Bits comprimidos
        """
        # Guardar estado
        self.current_tree = tree
        self.current_codes = codes
        self.current_frequencies = frequencies
        self.current_stats = stats
        self.current_original_text = original_text
        self.current_compressed_bits = compressed_bits
        
        # Actualizar vistas
        self.statistics_panel.update_statistics(stats, codes, frequencies)
        self.tree_viewer.update_tree(tree)
    
    def run(self) -> None:
        """Inicia el loop principal de la aplicación."""
        self.root.mainloop()
