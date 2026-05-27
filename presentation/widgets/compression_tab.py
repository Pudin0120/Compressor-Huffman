"""
Módulo presentation/widgets: compression_tab

Pestaña para compresión de archivos.

Autor: Huffman Compressor PRO
Licencia: MIT
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pathlib import Path
from infrastructure.file_handler import FileHandler
from core.huffman_compressor import HuffmanCompressor
from core.frequency_analyzer import FrequencyAnalyzer
from utils.metrics import get_compression_statistics
from utils.exceptions import HuffmanException


class CompressionTab(ttk.Frame):
    """Pestaña para compresión de archivos."""
    
    def __init__(self, parent, on_compress_callback=None, **kwargs):
        """
        Inicializa la pestaña de compresión.
        
        Args:
            parent: Widget padre
            on_compress_callback: Función callback cuando se comprime
        """
        super().__init__(parent, **kwargs)
        
        self.file_path = None
        self.original_text = None
        self.on_compress_callback = on_compress_callback
        self.file_handler = FileHandler()
        
        self._create_widgets()
    
    def _create_widgets(self) -> None:
        """Crea los widgets de la pestaña."""
        # Frame de selección de archivo
        file_frame = ttk.LabelFrame(self, text="Seleccionar Archivo", padding=15)
        file_frame.pack(fill=tk.X, padx=10, pady=10)
        
        button_frame = ttk.Frame(file_frame)
        button_frame.pack(fill=tk.X)
        
        self.load_button = ttk.Button(
            button_frame,
            text="📁 Cargar archivo .txt",
            command=self._load_file
        )
        self.load_button.pack(side=tk.LEFT, padx=5)
        
        self.file_label = ttk.Label(
            button_frame,
            text="No hay archivo cargado",
            font=("Arial", 9),
            foreground="#7F8C8D"
        )
        self.file_label.pack(side=tk.LEFT, padx=10)
        
        # Frame de vista previa
        preview_frame = ttk.LabelFrame(self, text="Vista Previa del Archivo", padding=10)
        preview_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))
        
        # Text widget con scrollbar
        scrollbar = ttk.Scrollbar(preview_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.text_preview = tk.Text(
            preview_frame,
            height=15,
            yscrollcommand=scrollbar.set,
            font=("Courier", 9),
            wrap=tk.WORD
        )
        self.text_preview.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.text_preview.yview)
        
        # Frame de botones de acción
        action_frame = ttk.Frame(self)
        action_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.compress_button = ttk.Button(
            action_frame,
            text="🔨 Comprimir Archivo",
            command=self._compress_file,
            state=tk.DISABLED
        )
        self.compress_button.pack(side=tk.LEFT, padx=5)
        
        self.clear_button = ttk.Button(
            action_frame,
            text="🗑️ Limpiar",
            command=self._clear
        )
        self.clear_button.pack(side=tk.LEFT, padx=5)
        
        # Frame de estado
        status_frame = ttk.Frame(self)
        status_frame.pack(fill=tk.X, padx=10, pady=(0, 10))
        
        self.status_label = ttk.Label(
            status_frame,
            text="Estado: Esperando archivo...",
            font=("Arial", 9),
            foreground="#3498DB"
        )
        self.status_label.pack(side=tk.LEFT)
    
    def _load_file(self) -> None:
        """Carga un archivo de texto."""
        filepath = filedialog.askopenfilename(
            title="Seleccionar archivo de texto",
            filetypes=[("Archivos de texto", "*.txt"), ("Todos", "*.*")]
        )
        
        if not filepath:
            return
        
        try:
            self.file_path = filepath
            self.original_text = self.file_handler.read_text_file(filepath)
            
            # Actualizar UI
            filename = Path(filepath).name
            self.file_label.config(
                text=f"✓ {filename} ({len(self.original_text)} caracteres)",
                foreground="#27AE60"
            )
            
            # Mostrar preview
            preview = self.original_text[:500]
            self.text_preview.delete("1.0", tk.END)
            self.text_preview.insert("1.0", preview)
            
            if len(self.original_text) > 500:
                self.text_preview.insert(tk.END, f"\n\n... ({len(self.original_text) - 500} caracteres más)")
            
            self.compress_button.config(state=tk.NORMAL)
            self.status_label.config(
                text="Estado: Archivo cargado correctamente",
                foreground="#27AE60"
            )
        
        except HuffmanException as e:
            messagebox.showerror("Error", f"Error al cargar archivo:\n{str(e)}")
            self.status_label.config(text=f"Error: {str(e)}", foreground="#E74C3C")
    
    def _compress_file(self) -> None:
        """Comprime el archivo cargado."""
        if not self.original_text:
            messagebox.showwarning("Advertencia", "Cargue un archivo primero")
            return
        
        try:
            self.status_label.config(text="Estado: Comprimiendo...", foreground="#F39C12")
            self.update()
            
            # Comprimir
            compressor = HuffmanCompressor()
            compressed_bits, codes, tree = compressor.compress(self.original_text)
            
            # Calcular estadísticas
            frequencies = FrequencyAnalyzer.analyze(self.original_text)
            stats = get_compression_statistics(self.original_text, compressed_bits, codes)
            
            # Callback
            if self.on_compress_callback:
                self.on_compress_callback(
                    tree=tree,
                    codes=codes,
                    frequencies=frequencies,
                    stats=stats,
                    original_text=self.original_text,
                    compressed_bits=compressed_bits
                )
            
            self.status_label.config(
                text="Estado: Compresión exitosa",
                foreground="#27AE60"
            )
            messagebox.showinfo(
                "Éxito",
                f"Archivo comprimido exitosamente\n"
                f"Ratio: {stats['compression_ratio']:.2f}%"
            )
        
        except HuffmanException as e:
            messagebox.showerror("Error de Compresión", str(e))
            self.status_label.config(text=f"Error: {str(e)}", foreground="#E74C3C")
    
    def _clear(self) -> None:
        """Limpia la pestaña."""
        self.file_path = None
        self.original_text = None
        self.file_label.config(
            text="No hay archivo cargado",
            foreground="#7F8C8D"
        )
        self.text_preview.delete("1.0", tk.END)
        self.compress_button.config(state=tk.DISABLED)
        self.status_label.config(text="Estado: Esperando archivo...")
