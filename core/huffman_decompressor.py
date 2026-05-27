"""
Módulo core: huffman_decompressor

Implementa el algoritmo de descompresión Huffman.

Autor: Huffman Compressor PRO
Licencia: MIT
"""

from typing import Tuple
from domain.huffman_node import HuffmanNode
from domain.huffman_tree import HuffmanTree
from utils.exceptions import DecompressionError


class HuffmanDecompressor:
    """
    Implementa el algoritmo de descompresión Huffman.
    
    Proceso:
    1. Reconstruir el árbol desde la tabla de códigos
    2. Decodificar bits usando el árbol
    
    Complejidad temporal: O(m) donde m=número_de_bits_comprimidos
    """
    
    @staticmethod
    def decompress(
        compressed_bits: str,
        tree: HuffmanTree
    ) -> str:
        """
        Descomprime una cadena de bits usando el árbol de Huffman.
        
        Args:
            compressed_bits: Cadena de bits comprimida (string de '0' y '1')
            tree: Árbol de Huffman para decodificación
            
        Returns:
            Texto original descomprimido
            
        Raises:
            DecompressionError: Si ocurre un error en descompresión
        """
        try:
            if not compressed_bits:
                return ""
            
            if tree.root is None:
                raise DecompressionError("Árbol de Huffman vacío")
            
            # Caso especial: un solo carácter único
            if tree.root.is_leaf():
                # Extraer el carácter del nodo raíz
                char = tree.root.char
                # Contar la cantidad de símbolos: 
                # cada '0' o '1' representa un símbolo en este caso especial
                return char * len(compressed_bits)
            
            # Decodificar usando el árbol
            return HuffmanDecompressor._decode_bits(compressed_bits, tree.root)
        
        except Exception as e:
            raise DecompressionError(f"Error durante descompresión: {str(e)}")
    
    @staticmethod
    def _decode_bits(compressed_bits: str, root: HuffmanNode) -> str:
        """
        Decodifica una cadena de bits usando el árbol de Huffman.
        
        Algoritmo:
        1. Comenzar desde la raíz
        2. Para cada bit:
           - Si es '0', ir a hijo izquierdo
           - Si es '1', ir a hijo derecho
        3. Si llegamos a una hoja, agregar carácter y volver a la raíz
        
        Args:
            compressed_bits: Cadena de bits
            root: Raíz del árbol de Huffman
            
        Returns:
            Texto decodificado
        """
        decoded = []
        current = root
        
        for bit in compressed_bits:
            # Navegar en el árbol según el bit
            if bit == '0':
                if current.left is None:
                    raise DecompressionError("Bit '0' pero no hay hijo izquierdo")
                current = current.left
            elif bit == '1':
                if current.right is None:
                    raise DecompressionError("Bit '1' pero no hay hijo derecho")
                current = current.right
            else:
                raise DecompressionError(f"Bit inválido: {repr(bit)}")
            
            # Si llegamos a una hoja, guardar carácter y volver a raíz
            if current.is_leaf():
                decoded.append(current.char)
                current = root
        
        return ''.join(decoded)
    
    @staticmethod
    def decompress_with_codes(
        compressed_bits: str,
        codes: dict
    ) -> str:
        """
        Descomprime usando una tabla inversa de códigos.
        
        Alternativa a usar el árbol, si se tiene la tabla de códigos.
        
        Args:
            compressed_bits: Cadena de bits comprimida
            codes: Diccionario {carácter: código_binario}
            
        Returns:
            Texto decodificado
            
        Raises:
            DecompressionError: Si hay un código inválido
        """
        # Crear tabla inversa: {código: carácter}
        inverse_codes = {code: char for char, code in codes.items()}
        
        decoded = []
        current_code = ""
        
        for bit in compressed_bits:
            current_code += bit
            
            # Verificar si el código actual existe
            if current_code in inverse_codes:
                decoded.append(inverse_codes[current_code])
                current_code = ""
        
        # Si sobra un código incompleto, es error
        if current_code:
            raise DecompressionError("Código incompleto al final del archivo")
        
        return ''.join(decoded)
