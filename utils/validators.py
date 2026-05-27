"""
Módulo utils: validadores

Proporciona funciones para validar archivos y datos de entrada.

Autor: Huffman Compressor PRO
Licencia: MIT
"""

import os
from pathlib import Path
from utils.constants import (
    FILE_EXTENSION_TXT,
    FILE_EXTENSION_HUFF,
    MAX_FILE_SIZE,
    MIN_FILE_SIZE,
)
from utils.exceptions import FileValidationError, EmptyFileError


def validate_file_exists(filepath: str) -> bool:
    """
    Valida que el archivo exista.
    
    Args:
        filepath: Ruta del archivo
        
    Returns:
        True si el archivo existe
        
    Raises:
        FileValidationError: Si el archivo no existe
    """
    if not os.path.exists(filepath):
        raise FileValidationError(f"El archivo no existe: {filepath}")
    return True


def validate_txt_file(filepath: str) -> bool:
    """
    Valida que el archivo sea un .txt válido.
    
    Args:
        filepath: Ruta del archivo
        
    Returns:
        True si es un archivo .txt válido
        
    Raises:
        FileValidationError: Si no es un .txt válido
    """
    validate_file_exists(filepath)
    
    path = Path(filepath)
    
    # Verificar extensión
    if path.suffix.lower() != FILE_EXTENSION_TXT:
        raise FileValidationError(f"El archivo debe tener extensión {FILE_EXTENSION_TXT}")
    
    # Verificar tamaño
    file_size = os.path.getsize(filepath)
    if file_size < MIN_FILE_SIZE:
        raise EmptyFileError("El archivo está vacío")
    
    if file_size > MAX_FILE_SIZE:
        raise FileValidationError(f"El archivo es muy grande (máx: {MAX_FILE_SIZE/1024/1024:.0f}MB)")
    
    return True


def validate_huff_file(filepath: str) -> bool:
    """
    Valida que el archivo sea un .huff válido.
    
    Args:
        filepath: Ruta del archivo
        
    Returns:
        True si es un archivo .huff válido
        
    Raises:
        FileValidationError: Si no es un .huff válido
    """
    validate_file_exists(filepath)
    
    path = Path(filepath)
    
    # Verificar extensión
    if path.suffix.lower() != FILE_EXTENSION_HUFF:
        raise FileValidationError(f"El archivo debe tener extensión {FILE_EXTENSION_HUFF}")
    
    # Verificar tamaño mínimo (header)
    file_size = os.path.getsize(filepath)
    if file_size < 10:  # Mínimo: magic bytes + version + tamaño
        raise FileValidationError("Archivo .huff corrupto o inválido")
    
    return True


def validate_text_encoding(text: str) -> bool:
    """
    Valida que el texto pueda ser codificado en UTF-8.
    
    Args:
        text: Texto a validar
        
    Returns:
        True si la codificación es válida
        
    Raises:
        FileValidationError: Si hay problemas de codificación
    """
    try:
        text.encode('utf-8')
        return True
    except UnicodeEncodeError as e:
        raise FileValidationError(f"Error de codificación: {e}")


def validate_binary_data(data: bytes) -> bool:
    """
    Valida que los datos binarios sean válidos.
    
    Args:
        data: Datos binarios
        
    Returns:
        True si los datos son válidos
        
    Raises:
        FileValidationError: Si los datos son inválidos
    """
    if not isinstance(data, bytes):
        raise FileValidationError("Los datos deben ser de tipo bytes")
    
    if len(data) == 0:
        raise FileValidationError("Los datos no pueden estar vacíos")
    
    return True


def get_file_size_mb(filepath: str) -> float:
    """
    Obtiene el tamaño del archivo en MB.
    
    Args:
        filepath: Ruta del archivo
        
    Returns:
        Tamaño en megabytes
    """
    size_bytes = os.path.getsize(filepath)
    return size_bytes / (1024 * 1024)
