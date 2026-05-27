"""
Módulo utils: métricas

Calcula métricas matemáticas y estadísticas de compresión.

Autor: Huffman Compressor PRO
Licencia: MIT
"""

import math
from typing import Dict, Tuple
from collections import Counter


def calculate_frequency(text: str) -> Dict[str, int]:
    """
    Calcula la frecuencia de cada carácter en el texto.
    
    Args:
        text: Texto a analizar
        
    Returns:
        Diccionario {carácter: frecuencia}
    """
    return dict(Counter(text))


def calculate_entropy(frequencies: Dict[str, int]) -> float:
    """
    Calcula la entropía de Shannon del texto.
    
    La entropía mide el promedio de información (en bits) por símbolo.
    Fórmula: H = -Σ(p_i * log2(p_i))
    
    Args:
        frequencies: Diccionario de frecuencias
        
    Returns:
        Entropía de Shannon en bits
    """
    total = sum(frequencies.values())
    entropy = 0.0
    
    for freq in frequencies.values():
        if freq > 0:
            p = freq / total
            entropy -= p * math.log2(p)
    
    return entropy


def calculate_average_code_length(codes: Dict[str, str], frequencies: Dict[str, int]) -> float:
    """
    Calcula la longitud media de los códigos Huffman.
    
    Fórmula: L = Σ(p_i * len(codigo_i))
    
    Args:
        codes: Diccionario {carácter: código binario}
        frequencies: Diccionario de frecuencias
        
    Returns:
        Longitud media de código en bits
    """
    total = sum(frequencies.values())
    avg_length = 0.0
    
    for char, code in codes.items():
        if char in frequencies:
            p = frequencies[char] / total
            avg_length += p * len(code)
    
    return avg_length


def calculate_efficiency(entropy: float, avg_code_length: float) -> float:
    """
    Calcula la eficiencia del código Huffman.
    
    Fórmula: η = (H / L) * 100%
    Rango: 0-100%, donde 100% es óptimo
    
    Args:
        entropy: Entropía de Shannon
        avg_code_length: Longitud media de código
        
    Returns:
        Eficiencia en porcentaje
    """
    if avg_code_length == 0:
        return 0.0
    
    efficiency = (entropy / avg_code_length) * 100
    return min(efficiency, 100.0)  # Nunca puede ser > 100%


def calculate_compression_ratio(original_size: int, compressed_size: int) -> float:
    """
    Calcula el ratio de compresión.
    
    Fórmula: Ratio = (compressed / original) * 100%
    
    Args:
        original_size: Tamaño original en bytes
        compressed_size: Tamaño comprimido en bytes
        
    Returns:
        Ratio de compresión en porcentaje
    """
    if original_size == 0:
        return 0.0
    
    ratio = (compressed_size / original_size) * 100
    return ratio


def calculate_space_savings(original_size: int, compressed_size: int) -> float:
    """
    Calcula el ahorro de espacio.
    
    Fórmula: Ahorro = ((original - compressed) / original) * 100%
    
    Args:
        original_size: Tamaño original en bytes
        compressed_size: Tamaño comprimido en bytes
        
    Returns:
        Ahorro en porcentaje
    """
    if original_size == 0:
        return 0.0
    
    savings = ((original_size - compressed_size) / original_size) * 100
    return max(savings, 0.0)  # Nunca puede ser negativo


def calculate_bits_per_symbol(total_bits: int, num_symbols: int) -> float:
    """
    Calcula los bits por símbolo promedio.
    
    Args:
        total_bits: Total de bits en el archivo comprimido
        num_symbols: Número total de símbolos
        
    Returns:
        Bits por símbolo
    """
    if num_symbols == 0:
        return 0.0
    
    return total_bits / num_symbols


def get_compression_statistics(
    original_text: str,
    compressed_bits: str,
    codes: Dict[str, str],
) -> Dict:
    """
    Calcula todas las estadísticas de compresión en un diccionario.
    
    Args:
        original_text: Texto original
        compressed_bits: Cadena de bits comprimida
        codes: Tabla de códigos Huffman
        
    Returns:
        Diccionario con todas las métricas
    """
    frequencies = calculate_frequency(original_text)
    entropy = calculate_entropy(frequencies)
    avg_length = calculate_average_code_length(codes, frequencies)
    efficiency = calculate_efficiency(entropy, avg_length)
    
    original_bits = len(original_text) * 8
    compressed_bits_count = len(compressed_bits)
    original_bytes = len(original_text)
    compressed_bytes = (compressed_bits_count + 7) // 8  # Redondeo hacia arriba
    
    ratio = calculate_compression_ratio(original_bytes, compressed_bytes)
    savings = calculate_space_savings(original_bytes, compressed_bytes)
    
    return {
        'original_size_bytes': original_bytes,
        'original_size_bits': original_bits,
        'compressed_size_bytes': compressed_bytes,
        'compressed_size_bits': compressed_bits_count,
        'compression_ratio': ratio,
        'space_savings': savings,
        'entropy': entropy,
        'average_code_length': avg_length,
        'efficiency': efficiency,
        'num_unique_chars': len(frequencies),
        'total_chars': len(original_text),
    }


def format_size(size_bytes: int) -> str:
    """
    Formatea un tamaño en bytes a unidad legible.
    
    Args:
        size_bytes: Tamaño en bytes
        
    Returns:
        Tamaño formateado (ej: "1.23 KB")
    """
    units = ['B', 'KB', 'MB', 'GB']
    size = float(size_bytes)
    
    for unit in units:
        if size < 1024:
            return f"{size:.2f} {unit}"
        size /= 1024
    
    return f"{size:.2f} TB"
