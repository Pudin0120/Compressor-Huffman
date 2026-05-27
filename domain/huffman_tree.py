"""
Módulo de dominio: HuffmanTree

Define la estructura del árbol de Huffman completo.

Autor: Huffman Compressor PRO
Licencia: MIT
"""

from typing import Optional, Dict
from domain.huffman_node import HuffmanNode


class HuffmanTree:
    """
    Representa el árbol de Huffman completo.
    
    El árbol se construye usando un algoritmo greedy donde:
    1. Se crean nodos hoja para cada carácter único
    2. Se combinan iterativamente los dos nodos de menor frecuencia
    3. Se repite hasta obtener una raíz única
    
    Attributes:
        root: Nodo raíz del árbol
        codes: Diccionario {carácter: código binario}
    """
    
    def __init__(self, root: Optional[HuffmanNode] = None):
        """
        Inicializa el árbol de Huffman.
        
        Args:
            root: Nodo raíz (None si se construye después)
        """
        self.root = root
        self._codes: Optional[Dict[str, str]] = None
    
    def build_codes(self) -> Dict[str, str]:
        """
        Genera los códigos Huffman desde la raíz.
        
        Realiza un recorrido DFS asignando '0' para la rama izquierda
        y '1' para la rama derecha.
        
        Returns:
            Diccionario {carácter: código binario}
            
        Raises:
            ValueError: Si no hay raíz en el árbol
        """
        if self.root is None:
            raise ValueError("No se puede generar códigos sin raíz")
        
        self._codes = {}
        self._build_codes_recursive(self.root, "")
        return self._codes
    
    def _build_codes_recursive(self, node: Optional[HuffmanNode], code: str) -> None:
        """
        Construye los códigos de forma recursiva (DFS).
        
        Args:
            node: Nodo actual
            code: Código binario acumulado hasta este punto
        """
        if node is None:
            return
        
        # Si es una hoja, guardar el código
        if node.is_leaf():
            self._codes[node.char] = code if code else "0"  # Caso especial: 1 carácter
            return
        
        # Recorrer subárbol izquierdo (agregar '0')
        if node.left:
            self._build_codes_recursive(node.left, code + "0")
        
        # Recorrer subárbol derecho (agregar '1')
        if node.right:
            self._build_codes_recursive(node.right, code + "1")
    
    @property
    def codes(self) -> Dict[str, str]:
        """
        Obtiene los códigos Huffman (se calculan si no existen).
        
        Returns:
            Diccionario {carácter: código binario}
        """
        if self._codes is None:
            self.build_codes()
        return self._codes
    
    def get_code(self, char: str) -> str:
        """
        Obtiene el código Huffman de un carácter.
        
        Args:
            char: Carácter a codificar
            
        Returns:
            Código binario del carácter
            
        Raises:
            KeyError: Si el carácter no está en el árbol
        """
        return self.codes[char]
    
    def get_height(self) -> int:
        """
        Calcula la altura del árbol.
        
        Returns:
            Altura del árbol (raíz a hoja más lejana)
        """
        if self.root is None:
            return 0
        return self._get_height_recursive(self.root)
    
    def _get_height_recursive(self, node: Optional[HuffmanNode]) -> int:
        """
        Calcula altura de forma recursiva.
        
        Args:
            node: Nodo actual
            
        Returns:
            Altura desde este nodo
        """
        if node is None:
            return 0
        
        if node.is_leaf():
            return 1
        
        left_height = self._get_height_recursive(node.left)
        right_height = self._get_height_recursive(node.right)
        return 1 + max(left_height, right_height)
    
    def get_total_nodes(self) -> int:
        """
        Cuenta el número total de nodos en el árbol.
        
        Returns:
            Número total de nodos
        """
        if self.root is None:
            return 0
        return self._count_nodes_recursive(self.root)
    
    def _count_nodes_recursive(self, node: Optional[HuffmanNode]) -> int:
        """
        Cuenta nodos de forma recursiva.
        
        Args:
            node: Nodo actual
            
        Returns:
            Número de nodos en el subárbol
        """
        if node is None:
            return 0
        
        return 1 + self._count_nodes_recursive(node.left) + self._count_nodes_recursive(node.right)
    
    def get_all_leaves(self) -> Dict[str, HuffmanNode]:
        """
        Obtiene todos los nodos hoja del árbol.
        
        Returns:
            Diccionario {carácter: nodo_hoja}
        """
        leaves = {}
        self._get_leaves_recursive(self.root, leaves)
        return leaves
    
    def _get_leaves_recursive(self, node: Optional[HuffmanNode], leaves: Dict) -> None:
        """
        Recolecta hojas de forma recursiva.
        
        Args:
            node: Nodo actual
            leaves: Diccionario para acumular hojas
        """
        if node is None:
            return
        
        if node.is_leaf():
            leaves[node.char] = node
            return
        
        self._get_leaves_recursive(node.left, leaves)
        self._get_leaves_recursive(node.right, leaves)
    
    def inorder_traversal(self) -> list:
        """
        Realiza un recorrido inorden (izq-raíz-der).
        
        Returns:
            Lista de caracteres en orden inorden
        """
        result = []
        self._inorder_recursive(self.root, result)
        return result
    
    def _inorder_recursive(self, node: Optional[HuffmanNode], result: list) -> None:
        """Recorrido inorden recursivo."""
        if node is None:
            return
        
        self._inorder_recursive(node.left, result)
        if node.is_leaf():
            result.append(node.char)
        self._inorder_recursive(node.right, result)
    
    def __repr__(self) -> str:
        """Representación en string del árbol."""
        if self.root is None:
            return "HuffmanTree(empty)"
        return f"HuffmanTree(height={self.get_height()}, nodes={self.get_total_nodes()})"
