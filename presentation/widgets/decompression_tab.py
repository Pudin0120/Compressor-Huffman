"""
Módulo presentation/widgets: decompression_tab

Pestaña para descompresión de archivos.

Autor: Huffman Compressor PRO
Licencia: MIT
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pathlib import Path
from infrastructure.file_handler import FileHandler
from infrastructure.deserializer import HuffmanDeserializer
from core.huffman_decompressor import HuffmanDecompressor
from domain.huffman_tree import HuffmanTree
from domain.huffman_node import HuffmanNode
from utils.exceptions import HuffmanException


class DecompressionTab(ttk.Frame):
    """Pestaña para descompresión de archivos."""
    
    def __init__(self, parent, **kwargs):
        """
        Inicializa la pestaña de descompresión.
        
        Args:
            parent: Widget padre
        """
        super().__init__(parent, **kwargs)
        
        self.file_path = None
        self.file_handler = FileHandler()
        
        self._create_widgets()
    
    def _create_widgets(self) -> None:
        """Crea los widgets de la pestaña."""
        # Frame de selección
        file_frame = ttk.LabelFrame(self, text="Seleccionar Archivo Comprimido", padding=15)
        file_frame.pack(fill=tk.X, padx=10, pady=10)
        
        button_frame = ttk.Frame(file_frame)
        button_frame.pack(fill=tk.X)
        
        self.load_button = ttk.Button(
            button_frame,
            text="📁 Cargar archivo .huff",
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
        
        # Frame de información
        info_frame = ttk.LabelFrame(self, text="Información del Archivo", padding=10)
        info_frame.pack(fill=tk.X, padx=10, pady=(0, 10))
        
        self.info_text = tk.Text(
            info_frame,
            height=6,
            font=("Courier", 9),
            state=tk.DISABLED
        )
        self.info_text.pack(fill=tk.BOTH, expand=True)
        
        # Frame de acciones
        action_frame = ttk.Frame(self)
        action_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.decompress_button = ttk.Button(
            action_frame,
            text="🔓 Descomprimir",
            command=self._decompress_file,
            state=tk.DISABLED
        )
        self.decompress_button.pack(side=tk.LEFT, padx=5)
        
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
        """Carga un archivo comprimido."""
        filepath = filedialog.askopenfilename(
            title="Seleccionar archivo comprimido",
            filetypes=[("Archivos Huffman", "*.huff"), ("Todos", "*.*")]
        )
        
        if not filepath:
            return
        
        try:
            self.file_path = filepath
            file_data = self.file_handler.read_binary_file(filepath)
            
            # Deserializar header
            compressed_bits, codes, original_size = HuffmanDeserializer.deserialize(file_data)
            
            # Actualizar UI
            filename = Path(filepath).name
            file_size = len(file_data)
            
            self.file_label.config(
                text=f"✓ {filename} ({file_size} bytes)",
                foreground="#27AE60"
            )
            
            # Mostrar información
            info = (
                f"Archivo: {filename}\n"
                f"Tamaño del archivo: {file_size} bytes\n"
                f"Tamaño original: {original_size} bytes\n"
                f"Caracteres únicos: {len(codes)}\n"
                f"Bits comprimidos: {len(compressed_bits)}"
            )
            
            self.info_text.config(state=tk.NORMAL)
            self.info_text.delete("1.0", tk.END)
            self.info_text.insert("1.0", info)
            self.info_text.config(state=tk.DISABLED)
            
            self.decompress_button.config(state=tk.NORMAL)
            self.status_label.config(
                text="Estado: Archivo cargado correctamente",
                foreground="#27AE60"
            )
        
        except HuffmanException as e:
            messagebox.showerror("Error", f"Error al cargar archivo:\n{str(e)}")
            self.status_label.config(text=f"Error: {str(e)}", foreground="#E74C3C")
    
    def _decompress_file(self) -> None:
        """Descomprime el archivo cargado."""
        if not self.file_path:
            messagebox.showwarning("Advertencia", "Cargue un archivo primero")
            return
        
        try:
            self.status_label.config(text="Estado: Descomprimiendo...", foreground="#F39C12")
            self.update()
            
            # Leer y deserializar
            file_data = self.file_handler.read_binary_file(self.file_path)
            compressed_bits, codes, original_size = HuffmanDeserializer.deserialize(file_data)
            
            # Reconstruir árbol
            tree = self._rebuild_tree_from_codes(codes)
            
            # Descomprimir
            original_text = HuffmanDecompressor.decompress(compressed_bits, tree)
            
            # Guardar archivo descomprimido
            base_path = Path(self.file_path).stem
            output_path = str(Path(self.file_path).parent / f"{base_path}_descomprimido.txt")
            
            self.file_handler.write_text_file(output_path, original_text)
            
            self.status_label.config(
                text="Estado: Descompresión exitosa",
                foreground="#27AE60"
            )
            
            messagebox.showinfo(
                "Éxito",
                f"Archivo descomprimido exitosamente\n"
                f"Guardado como: {Path(output_path).name}"
            )
        
        except HuffmanException as e:
            messagebox.showerror("Error de Descompresión", str(e))
            self.status_label.config(text=f"Error: {str(e)}", foreground="#E74C3C")
    
    def _rebuild_tree_from_codes(self, codes: dict) -> HuffmanTree:
        """
        Reconstruye el árbol de Huffman desde la tabla de códigos.
        
        Args:
            codes: Tabla {carácter: código binario}
            
        Returns:
            Árbol de Huffman reconstruido
        """
        if not codes:
            raise HuffmanException("Tabla de códigos vacía")
        
        # Crear raíz
        root = HuffmanNode(char=None, freq=0)
        
        # Insertar cada código en el árbol
        for char, code in codes.items():
            node = root
            
            for i, bit in enumerate(code):
                if bit == '0':
                    if node.left is None:
                        # Crear nodo hijo
                        if i == len(code) - 1:
                            # Es la última posición, crear hoja
                            node.left = HuffmanNode(char=char, freq=0)
                        else:
                            node.left = HuffmanNode(char=None, freq=0)
                    node = node.left
                
                elif bit == '1':
                    if node.right is None:
                        if i == len(code) - 1:
                            node.right = HuffmanNode(char=char, freq=0)
                        else:
                            node.right = HuffmanNode(char=None, freq=0)
                    node = node.right
        
        return HuffmanTree(root)
    
    def _clear(self) -> None:
        """Limpia la pestaña."""
        self.file_path = None
        self.file_label.config(
            text="No hay archivo cargado",
            foreground="#7F8C8D"
        )
        self.info_text.config(state=tk.NORMAL)
        self.info_text.delete("1.0", tk.END)
        self.info_text.config(state=tk.DISABLED)
        self.decompress_button.config(state=tk.DISABLED)
        self.status_label.config(text="Estado: Esperando archivo...")
