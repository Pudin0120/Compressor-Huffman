"""
Módulo utils: __init__.py

Exporta utilidades principales.
"""

from utils.constants import *
from utils.exceptions import *
from utils.validators import *
from utils.metrics import *

__all__ = [
    # Constantes
    "APP_NAME",
    "APP_VERSION",
    "FILE_EXTENSION_TXT",
    "FILE_EXTENSION_HUFF",
    "MAGIC_BYTES",
    # Excepciones
    "HuffmanException",
    "FileValidationError",
    "CompressionError",
    "DecompressionError",
    # Validadores
    "validate_file_exists",
    "validate_txt_file",
    "validate_huff_file",
    # Métricas
    "calculate_frequency",
    "calculate_entropy",
    "get_compression_statistics",
]
