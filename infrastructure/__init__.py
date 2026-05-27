"""
Módulo infrastructure: __init__.py

Exporta componentes de infraestructura.
"""

from infrastructure.file_handler import FileHandler
from infrastructure.serializer import HuffmanSerializer
from infrastructure.deserializer import HuffmanDeserializer

__all__ = [
    "FileHandler",
    "HuffmanSerializer",
    "HuffmanDeserializer",
]
