"""
Módulo utils: excepciones personalizadas

Define excepciones específicas de la aplicación para manejo robusto de errores.

Autor: Huffman Compressor PRO
Licencia: MIT
"""


class HuffmanException(Exception):
    """Excepción base para todas las excepciones de Huffman."""
    pass


class FileValidationError(HuffmanException):
    """Se lanza cuando un archivo no es válido."""
    pass


class CompressionError(HuffmanException):
    """Se lanza cuando ocurre un error durante la compresión."""
    pass


class DecompressionError(HuffmanException):
    """Se lanza cuando ocurre un error durante la descompresión."""
    pass


class SerializationError(HuffmanException):
    """Se lanza cuando ocurre un error en serialización."""
    pass


class DeserializationError(HuffmanException):
    """Se lanza cuando ocurre un error en deserialización."""
    pass


class InvalidHuffmanFile(HuffmanException):
    """Se lanza cuando un archivo .huff está corrupto o es inválido."""
    pass


class EmptyFileError(HuffmanException):
    """Se lanza cuando el archivo está vacío."""
    pass


class EncodingError(HuffmanException):
    """Se lanza cuando hay problemas con codificación/decodificación."""
    pass
