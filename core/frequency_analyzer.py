"""
Módulo core: frequency_analyzer

Analiza las frecuencias de caracteres en un texto.

Autor: Huffman Compressor PRO
Licencia: MIT
"""

from typing import Dict
from collections import Counter


class FrequencyAnalyzer:
    """
    Analiza la distribución de frecuencias de caracteres en un texto.
    
    Proporciona métodos para extraer información estadística que será
    usada como base para construir el árbol de Huffman.
    """
    
    @staticmethod
    def analyze(text: str) -> Dict[str, int]:
        """
        Realiza análisis de frecuencias de un texto.
        
        Args:
            text: Texto a analizar
            
        Returns:
            Diccionario ordenado {carácter: frecuencia}
        """
        if not text:
            return {}
        
        frequencies = Counter(text)
        
        # Retornar ordenado por frecuencia descendente
        return dict(sorted(
            frequencies.items(),
            key=lambda x: x[1],
            reverse=True
        ))
    
    @staticmethod
    def get_unique_chars(text: str) -> set:
        """
        Obtiene el conjunto de caracteres únicos.
        
        Args:
            text: Texto a analizar
            
        Returns:
            Set de caracteres únicos
        """
        return set(text)
    
    @staticmethod
    def get_char_count(text: str) -> int:
        """
        Obtiene la cantidad total de caracteres.
        
        Args:
            text: Texto a analizar
            
        Returns:
            Número de caracteres
        """
        return len(text)
    
    @staticmethod
    def get_unicode_info(text: str) -> Dict:
        """
        Obtiene información sobre los códigos Unicode en el texto.
        
        Args:
            text: Texto a analizar
            
        Returns:
            Diccionario con información Unicode
        """
        if not text:
            return {'min': None, 'max': None, 'avg': None}
        
        codes = [ord(c) for c in set(text)]
        
        return {
            'min': min(codes),
            'max': max(codes),
            'avg': sum(codes) / len(codes),
            'unique_count': len(codes),
        }
