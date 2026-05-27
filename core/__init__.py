"""
Módulo core: __init__.py

Exporta componentes principales del core.
"""

from core.frequency_analyzer import FrequencyAnalyzer
from core.huffman_compressor import HuffmanCompressor
from core.huffman_decompressor import HuffmanDecompressor

__all__ = [
    "FrequencyAnalyzer",
    "HuffmanCompressor",
    "HuffmanDecompressor",
]
