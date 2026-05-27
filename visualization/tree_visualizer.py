"""
Módulo visualization: tree_visualizer

Visualiza el árbol de Huffman en la interfaz gráfica.

Autor: Huffman Compressor PRO
Licencia: MIT
"""

import tkinter as tk
from tkinter import Canvas
from typing import Optional, Tuple
from domain.huffman_node import HuffmanNode
from domain.huffman_tree import HuffmanTree


class TreeVisualizer:
    """
    Visualiza un árbol de Huffman en un Tkinter Canvas.
    
    Renderiza el árbol de forma visual mostrando:
    - Nodos hoja con caracteres y frecuencias
    - Nodos internos con frecuencias totales
    - Conexiones entre nodos (arcos)
    - Etiquetas '0' y '1' en las ramas
    """
    
    def __init__(self, canvas: Canvas, tree: HuffmanTree):
        """
        Inicializa el visualizador.
        
        Args:
            canvas: Widget Canvas de Tkinter
            tree: Árbol de Huffman a visualizar
        """
        self.canvas = canvas
        self.tree = tree
        self.node_radius = 25
        self.h_spacing = 80
        self.v_spacing = 60
        self.colors = {
            'leaf': '#27AE60',      # Verde
            'internal': '#3498DB',  # Azul
            'text': '#FFFFFF',      # Blanco
            'edge': '#34495E',      # Gris oscuro
        }
    
    def draw(self) -> None:
        """
        Dibuja el árbol en el canvas.
        
        Limpia el canvas y dibuja el árbol completo.
        """
        self.canvas.delete("all")
        
        if self.tree.root is None:
            self._draw_empty_message()
            return
        
        # Calcular dimensiones
        height = self.tree.get_height()
        width_estimate = self._estimate_width(self.tree.root)
        
        # Ajustar canvas si es necesario
        self.canvas.config(width=max(600, width_estimate), height=max(400, height * self.v_spacing + 50))
        
        # Dibujar árbol recursivamente
        x_start = max(600, width_estimate) // 2
        self._draw_node(self.tree.root, x_start, 30, None, None, "")
    
    def _draw_node(
        self,
        node: Optional[HuffmanNode],
        x: int,
        y: int,
        parent_x: Optional[int],
        parent_y: Optional[int],
        edge_label: str
    ) -> Tuple[int, int]:
        """
        Dibuja recursivamente un nodo y sus subnodos.
        
        Args:
            node: Nodo a dibujar
            x: Posición X
            y: Posición Y
            parent_x: Posición X del padre
            parent_y: Posición Y del padre
            edge_label: Etiqueta de la rama ('0' o '1')
            
        Returns:
            Tupla (x, y) de la posición del nodo
        """
        if node is None:
            return x, y
        
        # Dibujar arco hacia el padre
        if parent_x is not None and parent_y is not None:
            self.canvas.create_line(
                parent_x, parent_y,
                x, y,
                fill=self.colors['edge'],
                width=2
            )
            
            # Dibujar etiqueta del arco
            if edge_label:
                mid_x = (parent_x + x) // 2
                mid_y = (parent_y + y) // 2
                self.canvas.create_text(
                    mid_x, mid_y - 10,
                    text=edge_label,
                    font=("Arial", 9, "bold"),
                    fill=self.colors['edge']
                )
        
        # Determinar color según tipo de nodo
        if node.is_leaf():
            color = self.colors['leaf']
            # Mostrar carácter especial
            char_display = self._format_char(node.char)
            text = f"{char_display}\n{node.freq}"
        else:
            color = self.colors['internal']
            text = str(node.freq)
        
        # Dibujar círculo del nodo
        self.canvas.create_oval(
            x - self.node_radius,
            y - self.node_radius,
            x + self.node_radius,
            y + self.node_radius,
            fill=color,
            outline=self.colors['text'],
            width=2
        )
        
        # Dibujar texto
        self.canvas.create_text(
            x, y,
            text=text,
            font=("Arial", 8, "bold"),
            fill=self.colors['text'],
            width=40
        )
        
        # Dibujar subárboles
        if node.left or node.right:
            x_offset = self._get_subtree_width(node) // 2
            
            if node.left:
                left_x = x - x_offset - self.h_spacing // 2
                self._draw_node(node.left, left_x, y + self.v_spacing, x, y, "0")
            
            if node.right:
                right_x = x + x_offset + self.h_spacing // 2
                self._draw_node(node.right, right_x, y + self.v_spacing, x, y, "1")
        
        return x, y
    
    def _estimate_width(self, node: Optional[HuffmanNode], level: int = 0) -> int:
        """
        Estima el ancho necesario para dibujar el árbol.
        
        Args:
            node: Nodo raíz
            level: Nivel actual en el árbol
            
        Returns:
            Ancho estimado en píxeles
        """
        if node is None:
            return 0
        
        if node.is_leaf():
            return self.h_spacing
        
        left_width = self._estimate_width(node.left, level + 1)
        right_width = self._estimate_width(node.right, level + 1)
        
        return max(left_width + right_width, self.h_spacing)
    
    def _get_subtree_width(self, node: Optional[HuffmanNode]) -> int:
        """
        Calcula el ancho de un subárbol.
        
        Args:
            node: Nodo raíz del subárbol
            
        Returns:
            Ancho en píxeles
        """
        if node is None or node.is_leaf():
            return self.h_spacing
        
        left_width = self._get_subtree_width(node.left)
        right_width = self._get_subtree_width(node.right)
        
        return left_width + right_width
    
    def _format_char(self, char: str) -> str:
        """
        Formatea un carácter para mostrar especiales de manera legible.
        
        Args:
            char: Carácter a formatear
            
        Returns:
            Carácter formateado
        """
        special_chars = {
            '\n': '\\n',
            '\t': '\\t',
            '\r': '\\r',
            ' ': '[sp]',
        }
        return special_chars.get(char, char)
    
    def _draw_empty_message(self) -> None:
        """Dibuja mensaje cuando el árbol está vacío."""
        self.canvas.create_text(
            300, 200,
            text="No hay árbol para mostrar\nComprima un archivo primero",
            font=("Arial", 12),
            fill="#7F8C8D"
        )
