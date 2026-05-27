"""
Módulo infrastructure: file_handler

Maneja lectura y escritura de archivos de forma segura.

Autor: Huffman Compressor PRO
Licencia: MIT
"""

import os
from pathlib import Path
from utils.constants import DEFAULT_ENCODING, FILE_EXTENSION_TXT, FILE_EXTENSION_HUFF
from utils.exceptions import FileValidationError
from utils.validators import validate_file_exists, validate_txt_file, validate_huff_file


class FileHandler:
    """
    Maneja operaciones de I/O para archivos de texto y comprimidos.
    
    Proporciona métodos seguros para:
    - Leer archivos .txt
    - Escribir archivos .txt
    - Leer archivos .huff (binarios)
    - Escribir archivos .huff (binarios)
    """
    
    @staticmethod
    def read_text_file(filepath: str) -> str:
        """
        Lee un archivo de texto de forma segura.
        
        Args:
            filepath: Ruta del archivo
            
        Returns:
            Contenido del archivo como string
            
        Raises:
            FileValidationError: Si hay problemas con el archivo
        """
        validate_txt_file(filepath)
        
        try:
            with open(filepath, 'r', encoding=DEFAULT_ENCODING) as f:
                content = f.read()
            return content
        except UnicodeDecodeError as e:
            raise FileValidationError(f"Error de codificación UTF-8: {e}")
        except IOError as e:
            raise FileValidationError(f"Error al leer archivo: {e}")
    
    @staticmethod
    def write_text_file(filepath: str, content: str, overwrite: bool = True) -> bool:
        """
        Escribe contenido a un archivo de texto.
        
        Args:
            filepath: Ruta del archivo
            content: Contenido a escribir
            overwrite: Si False, lanza error si existe
            
        Returns:
            True si se escribió exitosamente
            
        Raises:
            FileValidationError: Si hay problemas
        """
        try:
            # Verificar si existe y no queremos sobrescribir
            if os.path.exists(filepath) and not overwrite:
                raise FileValidationError(f"El archivo ya existe: {filepath}")
            
            # Crear directorio si no existe
            os.makedirs(os.path.dirname(filepath), exist_ok=True)
            
            # Escribir archivo
            with open(filepath, 'w', encoding=DEFAULT_ENCODING) as f:
                f.write(content)
            
            return True
        except IOError as e:
            raise FileValidationError(f"Error al escribir archivo: {e}")
    
    @staticmethod
    def read_binary_file(filepath: str) -> bytes:
        """
        Lee un archivo binario de forma segura.
        
        Args:
            filepath: Ruta del archivo
            
        Returns:
            Contenido del archivo como bytes
            
        Raises:
            FileValidationError: Si hay problemas
        """
        validate_file_exists(filepath)
        
        try:
            with open(filepath, 'rb') as f:
                content = f.read()
            return content
        except IOError as e:
            raise FileValidationError(f"Error al leer archivo binario: {e}")
    
    @staticmethod
    def write_binary_file(filepath: str, data: bytes, overwrite: bool = True) -> bool:
        """
        Escribe datos binarios a un archivo.
        
        Args:
            filepath: Ruta del archivo
            data: Datos binarios a escribir
            overwrite: Si False, lanza error si existe
            
        Returns:
            True si se escribió exitosamente
            
        Raises:
            FileValidationError: Si hay problemas
        """
        try:
            # Verificar si existe y no queremos sobrescribir
            if os.path.exists(filepath) and not overwrite:
                raise FileValidationError(f"El archivo ya existe: {filepath}")
            
            # Crear directorio si no existe
            dir_path = os.path.dirname(filepath)
            if dir_path:
                os.makedirs(dir_path, exist_ok=True)
            
            # Escribir archivo
            with open(filepath, 'wb') as f:
                f.write(data)
            
            return True
        except IOError as e:
            raise FileValidationError(f"Error al escribir archivo binario: {e}")
    
    @staticmethod
    def get_file_size(filepath: str) -> int:
        """
        Obtiene el tamaño de un archivo en bytes.
        
        Args:
            filepath: Ruta del archivo
            
        Returns:
            Tamaño en bytes
            
        Raises:
            FileValidationError: Si el archivo no existe
        """
        validate_file_exists(filepath)
        return os.path.getsize(filepath)
    
    @staticmethod
    def file_exists(filepath: str) -> bool:
        """
        Verifica si un archivo existe.
        
        Args:
            filepath: Ruta del archivo
            
        Returns:
            True si existe
        """
        return os.path.exists(filepath)
    
    @staticmethod
    def delete_file(filepath: str) -> bool:
        """
        Elimina un archivo.
        
        Args:
            filepath: Ruta del archivo
            
        Returns:
            True si se eliminó exitosamente
        """
        if os.path.exists(filepath):
            os.remove(filepath)
            return True
        return False
    
    @staticmethod
    def get_filename_without_extension(filepath: str) -> str:
        """
        Obtiene el nombre del archivo sin extensión.
        
        Args:
            filepath: Ruta del archivo
            
        Returns:
            Nombre sin extensión
        """
        return Path(filepath).stem
    
    @staticmethod
    def get_file_extension(filepath: str) -> str:
        """
        Obtiene la extensión del archivo.
        
        Args:
            filepath: Ruta del archivo
            
        Returns:
            Extensión (incluye el punto)
        """
        return Path(filepath).suffix
