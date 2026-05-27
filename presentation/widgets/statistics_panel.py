"""
Módulo presentation/widgets: statistics_panel

Panel que muestra estadísticas y métricas de compresión.

Autor: Huffman Compressor PRO
Licencia: MIT
"""

import tkinter as tk
from tkinter import ttk
from typing import Optional, Dict
from utils.metrics import format_size


class StatisticsPanel(ttk.Frame):
    """
    Panel que muestra estadísticas detalladas de compresión.
    
    Visualiza:
    - Tamaño original vs comprimido
    - Ratio de compresión
    - Métricas matemáticas (entropía, eficiencia)
    - Tabla de frecuencias
    - Tabla de códigos
    """
    
    def __init__(self, parent, **kwargs):
        """
        Inicializa el panel de estadísticas.
        
        Args:
            parent: Widget padre
        """
        super().__init__(parent, **kwargs)
        
        self.stats = {}
        self.codes = {}
        self.frequencies = {}
        
        self._create_widgets()
    
    def _create_widgets(self) -> None:
        """Crea los widgets del panel."""
        # Frame principal con scroll
        main_frame = ttk.Frame(self)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # --- SECCIÓN DE MÉTRICAS RESUMIDAS ---
        metrics_frame = self._create_metrics_frame(main_frame)
        metrics_frame.pack(fill=tk.X, pady=(0, 10))
        
        # --- SECCIÓN DE TABLA DE CÓDIGOS ---
        codes_frame = self._create_codes_frame(main_frame)
        codes_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        # --- SECCIÓN DE TABLA DE FRECUENCIAS ---
        freq_frame = self._create_frequencies_frame(main_frame)
        freq_frame.pack(fill=tk.BOTH, expand=True)
    
    def _create_metrics_frame(self, parent) -> ttk.Frame:
        """Crea frame de métricas resumidas."""
        frame = ttk.LabelFrame(parent, text="Métricas de Compresión", padding=10)
        
        # Grid 2x4 para métricas
        metrics_grid = ttk.Frame(frame)
        metrics_grid.pack(fill=tk.X)
        
        self.metric_labels = {}
        
        metrics_info = [
            ("Tamaño Original", "original_size"),
            ("Tamaño Comprimido", "compressed_size"),
            ("Ratio de Compresión", "compression_ratio"),
            ("Ahorro de Espacio", "space_savings"),
            ("Entropía (Shannon)", "entropy"),
            ("Longitud Media", "average_code_length"),
            ("Eficiencia", "efficiency"),
            ("Caracteres Únicos", "num_unique_chars"),
        ]
        
        for idx, (label_text, key) in enumerate(metrics_info):
            row = idx // 2
            col = idx % 2
            
            label = ttk.Label(
                metrics_grid,
                text=f"{label_text}:",
                font=("Arial", 9, "bold")
            )
            label.grid(row=row, column=col*2, sticky="w", padx=5, pady=5)
            
            value_label = ttk.Label(
                metrics_grid,
                text="---",
                font=("Arial", 9),
                foreground="#27AE60"
            )
            value_label.grid(row=row, column=col*2+1, sticky="e", padx=5, pady=5)
            
            self.metric_labels[key] = value_label
        
        return frame
    
    def _create_codes_frame(self, parent) -> ttk.Frame:
        """Crea frame con tabla de códigos."""
        frame = ttk.LabelFrame(parent, text="Tabla de Códigos Huffman", padding=10)
        
        # Treeview para códigos
        columns = ("Carácter", "Código Binario", "Longitud")
        self.codes_tree = ttk.Treeview(
            frame,
            columns=columns,
            height=6,
            show="headings"
        )
        
        # Configurar columnas
        self.codes_tree.column("Carácter", width=100)
        self.codes_tree.column("Código Binario", width=200)
        self.codes_tree.column("Longitud", width=80)
        
        for col in columns:
            self.codes_tree.heading(col, text=col)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(frame, orient=tk.VERTICAL, command=self.codes_tree.yview)
        self.codes_tree.config(yscrollcommand=scrollbar.set)
        
        # Pack
        self.codes_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        return frame
    
    def _create_frequencies_frame(self, parent) -> ttk.Frame:
        """Crea frame con tabla de frecuencias."""
        frame = ttk.LabelFrame(parent, text="Frecuencias de Caracteres", padding=10)
        
        # Treeview para frecuencias
        columns = ("Carácter", "Frecuencia", "Porcentaje")
        self.freq_tree = ttk.Treeview(
            frame,
            columns=columns,
            height=6,
            show="headings"
        )
        
        # Configurar columnas
        self.freq_tree.column("Carácter", width=100)
        self.freq_tree.column("Frecuencia", width=100)
        self.freq_tree.column("Porcentaje", width=100)
        
        for col in columns:
            self.freq_tree.heading(col, text=col)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(frame, orient=tk.VERTICAL, command=self.freq_tree.yview)
        self.freq_tree.config(yscrollcommand=scrollbar.set)
        
        # Pack
        self.freq_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        return frame
    
    def update_statistics(self, stats: Dict, codes: Dict, frequencies: Dict) -> None:
        """
        Actualiza las estadísticas mostradas.
        
        Args:
            stats: Diccionario de estadísticas
            codes: Tabla de códigos
            frequencies: Tabla de frecuencias
        """
        self.stats = stats
        self.codes = codes
        self.frequencies = frequencies
        
        # Actualizar métricas
        self._update_metrics()
        
        # Actualizar tablas
        self._update_codes_table()
        self._update_frequencies_table()
    
    def _update_metrics(self) -> None:
        """Actualiza los labels de métricas."""
        if not self.stats:
            return
        
        # Mapeo de claves a formateo
        formatting = {
            'original_size': lambda v: format_size(v),
            'compressed_size': lambda v: format_size(v),
            'compression_ratio': lambda v: f"{v:.2f}%",
            'space_savings': lambda v: f"{v:.2f}%",
            'entropy': lambda v: f"{v:.4f} bits",
            'average_code_length': lambda v: f"{v:.4f} bits",
            'efficiency': lambda v: f"{v:.2f}%",
            'num_unique_chars': lambda v: f"{v}",
        }
        
        for key, label in self.metric_labels.items():
            if key in self.stats:
                value = self.stats[key]
                formatter = formatting.get(key, str)
                label.config(text=formatter(value))
    
    def _update_codes_table(self) -> None:
        """Actualiza la tabla de códigos."""
        # Limpiar tabla actual
        for item in self.codes_tree.get_children():
            self.codes_tree.delete(item)
        
        # Insertar nuevos datos
        for char, code in sorted(self.codes.items(), key=lambda x: x[1]):
            # Formatear carácter especial
            char_display = self._format_char(char)
            
            self.codes_tree.insert(
                "",
                tk.END,
                values=(char_display, code, len(code))
            )
    
    def _update_frequencies_table(self) -> None:
        """Actualiza la tabla de frecuencias."""
        # Limpiar tabla actual
        for item in self.freq_tree.get_children():
            self.freq_tree.delete(item)
        
        # Calcular total
        total = sum(self.frequencies.values())
        
        # Insertar datos ordenados por frecuencia
        for char, freq in sorted(self.frequencies.items(), key=lambda x: x[1], reverse=True):
            char_display = self._format_char(char)
            percentage = (freq / total * 100) if total > 0 else 0
            
            self.freq_tree.insert(
                "",
                tk.END,
                values=(char_display, freq, f"{percentage:.2f}%")
            )
    
    def _format_char(self, char: str) -> str:
        """Formatea caracteres especiales."""
        special = {
            '\n': '\\n (newline)',
            '\t': '\\t (tab)',
            '\r': '\\r (carriage)',
            ' ': '(space)',
        }
        return special.get(char, char)
    
    def clear(self) -> None:
        """Limpia todas las estadísticas."""
        self.stats = {}
        self.codes = {}
        self.frequencies = {}
        
        # Limpiar labels
        for label in self.metric_labels.values():
            label.config(text="---")
        
        # Limpiar tablas
        for item in self.codes_tree.get_children():
            self.codes_tree.delete(item)
        for item in self.freq_tree.get_children():
            self.freq_tree.delete(item)
