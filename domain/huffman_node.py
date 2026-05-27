"""
Módulo de dominio: HuffmanNode

Define la entidad Nodo para construir el árbol de Huffman.
Representa tanto hojas (caracteres) como nodos internos.

Autor: Huffman Compressor PRO
Licencia: MIT
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class HuffmanNode:
    """
    Representa un nodo en el árbol de Huffman.
    
    Attributes:
        char: Carácter representado (None si es nodo interno)
        freq: Frecuencia del carácter en el texto
        left: Referencia al hijo izquierdo
        right: Referencia al hijo derecho
        
    Propiedades especiales:
        - Un nodo hoja tiene left=None y right=None
        - Un nodo interno tiene ambos hijos (o será la raíz)
        - Se puede comparar por frecuencia para usar en min-heap
    """
    
    char: Optional[str]
    freq: int
    left: Optional['HuffmanNode'] = None
    right: Optional['HuffmanNode'] = None
    
    def __lt__(self, other: 'HuffmanNode') -> bool:
        """
        Comparación para ordenamiento en min-heap.
        
        Se ordena por frecuencia. Si las frecuencias son iguales,
        se ordena por carácter para consistencia (estabilidad).
        
        Args:
            other: Otro nodo para comparar
            
        Returns:
            True si este nodo tiene menor prioridad que other
        """
        if self.freq != other.freq:
            return self.freq < other.freq
        # Para nodos internos (char=None), usamos repr para comparación
        self_char = self.char if self.char is not None else ""
        other_char = other.char if other.char is not None else ""
        return self_char < other_char
    
    def __le__(self, other: 'HuffmanNode') -> bool:
        """Menor o igual que."""
        return self < other or self == other
    
    def __gt__(self, other: 'HuffmanNode') -> bool:
        """Mayor que."""
        return not self <= other
    
    def __ge__(self, other: 'HuffmanNode') -> bool:
        """Mayor o igual que."""
        return not self < other
    
    def __eq__(self, other: object) -> bool:
        """Igualdad por frecuencia y carácter."""
        if not isinstance(other, HuffmanNode):
            return NotImplemented
        return self.freq == other.freq and self.char == other.char
    
    def is_leaf(self) -> bool:
        """
        Determina si este es un nodo hoja.
        
        Returns:
            True si es un nodo hoja (representa un carácter)
        """
        return self.left is None and self.right is None
    
    def is_internal(self) -> bool:
        """
        Determina si este es un nodo interno.
        
        Returns:
            True si es un nodo interno (tiene hijos)
        """
        return not self.is_leaf()
    
    def __repr__(self) -> str:
        """Representación en string del nodo."""
        if self.char is None:
            return f"InternalNode(freq={self.freq})"
        return f"LeafNode(char={repr(self.char)}, freq={self.freq})"
    
    def __hash__(self) -> int:
        """Permite usar nodos en sets y como keys de diccionario."""
        return hash((self.char, self.freq, id(self)))
