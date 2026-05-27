"""
Módulo core: huffman_compressor

Implementa el algoritmo de compresión Huffman.

Autor: Huffman Compressor PRO
Licencia: MIT
"""

import heapq
from typing import Dict, Tuple
from domain.huffman_node import HuffmanNode
from domain.huffman_tree import HuffmanTree
from utils.exceptions import CompressionError


class HuffmanCompressor:
    """
    Implementa el algoritmo de compresión Huffman.
    
    Proceso:
    1. Análisis de frecuencias
    2. Construcción del árbol con min-heap
    3. Generación de códigos binarios
    4. Codificación del texto
    
    Complejidad temporal: O(n + k*log(k)) donde n=tamaño_texto, k=caracteres_únicos
    """
    
    def __init__(self):
        """Inicializa el compresor."""
        self.tree: HuffmanTree = None
        self.codes: Dict[str, str] = {}
    
    def compress(self, text: str) -> Tuple[str, Dict[str, str], HuffmanTree]:
        """
        Comprime un texto usando el algoritmo de Huffman.
        
        Args:
            text: Texto a comprimir
            
        Returns:
            Tupla (texto_comprimido_en_bits, tabla_de_códigos, árbol)
            
        Raises:
            CompressionError: Si ocurre un error en la compresión
        """
        try:
            if not text:
                raise CompressionError("El texto está vacío")
            
            # Paso 1: Construir el árbol
            self.tree = self._build_huffman_tree(text)
            
            # Paso 2: Generar códigos
            self.codes = self.tree.build_codes()
            
            # Paso 3: Codificar el texto
            compressed_bits = self._encode_text(text)
            
            return compressed_bits, self.codes, self.tree
        
        except Exception as e:
            raise CompressionError(f"Error durante compresión: {str(e)}")
    
    def _build_huffman_tree(self, text: str) -> HuffmanTree:
        """
        Construye el árbol de Huffman usando un min-heap.
        
        Algoritmo:
        1. Crear nodos hoja para cada carácter único
        2. Agregar a min-heap ordenado por frecuencia
        3. Mientras haya más de un nodo:
           a. Extraer dos nodos de menor frecuencia
           b. Crear nodo padre con suma de frecuencias
           c. Reinsertar padre en heap
        4. El último nodo es la raíz
        
        Args:
            text: Texto de entrada
            
        Returns:
            Árbol de Huffman completo
        """
        # Caso especial: un solo carácter único
        if len(set(text)) == 1:
            char = text[0]
            root = HuffmanNode(char=char, freq=len(text))
            return HuffmanTree(root)
        
        # Calcular frecuencias
        frequencies = {}
        for char in text:
            frequencies[char] = frequencies.get(char, 0) + 1
        
        # Crear nodos hoja y agregar a heap
        heap = []
        for char, freq in frequencies.items():
            node = HuffmanNode(char=char, freq=freq)
            heapq.heappush(heap, node)
        
        # Construir árbol desde la base
        while len(heap) > 1:
            # Extraer dos nodos de menor frecuencia
            left = heapq.heappop(heap)
            right = heapq.heappop(heap)
            
            # Crear nodo padre
            parent = HuffmanNode(
                char=None,  # Nodo interno
                freq=left.freq + right.freq,
                left=left,
                right=right
            )
            
            # Reinsertar en heap
            heapq.heappush(heap, parent)
        
        # El último nodo es la raíz
        root = heap[0]
        return HuffmanTree(root)
    
    def _encode_text(self, text: str) -> str:
        """
        Codifica el texto usando los códigos Huffman generados.
        
        Args:
            text: Texto a codificar
            
        Returns:
            Cadena de bits (string de '0' y '1')
        """
        encoded = []
        
        for char in text:
            if char not in self.codes:
                raise CompressionError(f"Carácter no encontrado en tabla de códigos: {repr(char)}")
            
            encoded.append(self.codes[char])
        
        return ''.join(encoded)
    
    def get_codes(self) -> Dict[str, str]:
        """
        Obtiene la tabla de códigos del último árbol generado.
        
        Returns:
            Diccionario {carácter: código_binario}
        """
        return self.codes
    
    def get_tree(self) -> HuffmanTree:
        """
        Obtiene el árbol del último compresor.
        
        Returns:
            Árbol de Huffman
        """
        return self.tree
