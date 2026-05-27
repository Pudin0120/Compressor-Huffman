"""
Módulo infrastructure: serializer

Serializa datos de Huffman a formato binario .huff.

Autor: Huffman Compressor PRO
Licencia: MIT
"""

import struct
import json
from typing import Dict, Tuple
from utils.constants import MAGIC_BYTES, FILE_VERSION
from utils.exceptions import SerializationError


class HuffmanSerializer:
    """
    Serializa un árbol de Huffman y datos comprimidos a formato binario.
    
    Formato del archivo .huff:
    ┌─────────────────────────────────────────────┐
    │ Header (20 bytes)                           │
    ├─────────────────────────────────────────────┤
    │ - Magic Bytes: 'HUFF' (4 bytes)             │
    │ - Version: 1 (1 byte)                       │
    │ - Reserved: 3 bytes                         │
    │ - Original Size: 4 bytes (uint32)           │
    │ - Codes Size: 4 bytes (uint32)              │
    │ - Padding Bits: 1 byte (0-7)                │
    │ - Compressed Size: 4 bytes (uint32)         │
    ├─────────────────────────────────────────────┤
    │ Codes Section (JSON)                        │
    │ - Tabla de códigos serializada en JSON      │
    │ - Tamaño especificado en header             │
    ├─────────────────────────────────────────────┤
    │ Compressed Data Section (Binary)            │
    │ - Bits comprimidos convertidos a bytes      │
    │ - Tamaño calculado del header               │
    └─────────────────────────────────────────────┘
    """
    
    @staticmethod
    def serialize(
        compressed_bits: str,
        codes: Dict[str, str],
        original_text: str
    ) -> bytes:
        """
        Serializa datos comprimidos a formato binario .huff.
        
        Args:
            compressed_bits: Cadena de bits comprimida
            codes: Tabla de códigos {carácter: código}
            original_text: Texto original (para guardar tamaño)
            
        Returns:
            Datos binarios listos para escribir a archivo
            
        Raises:
            SerializationError: Si hay problemas en serialización
        """
        try:
            # Convertir bits a bytes
            compressed_bytes = HuffmanSerializer._bits_to_bytes(compressed_bits)
            
            # Serializar tabla de códigos a JSON
            codes_json = json.dumps(codes, ensure_ascii=False)
            codes_bytes = codes_json.encode('utf-8')
            
            # Calcular padding
            padding_bits = (8 - len(compressed_bits) % 8) % 8
            
            # Crear header
            header = HuffmanSerializer._create_header(
                original_size=len(original_text),
                codes_size=len(codes_bytes),
                padding_bits=padding_bits,
                compressed_size=len(compressed_bytes)
            )
            
            # Combinar: header + codes + data
            return header + codes_bytes + compressed_bytes
        
        except Exception as e:
            raise SerializationError(f"Error durante serialización: {str(e)}")
    
    @staticmethod
    def _create_header(
        original_size: int,
        codes_size: int,
        padding_bits: int,
        compressed_size: int
    ) -> bytes:
        """
        Crea el header de 20 bytes para el archivo .huff.
        
        Args:
            original_size: Tamaño del texto original
            codes_size: Tamaño de la tabla JSON
            padding_bits: Bits de relleno (0-7)
            compressed_size: Tamaño de datos comprimidos
            
        Returns:
            Header como bytes (20 bytes exactos)
        """
        header = bytearray()
        
        # Magic bytes (4 bytes)
        header.extend(MAGIC_BYTES)
        
        # Version (1 byte)
        header.append(FILE_VERSION)
        
        # Reserved (3 bytes)
        header.extend(b'\x00\x00\x00')
        
        # Original size (4 bytes, uint32, big-endian)
        header.extend(struct.pack('>I', original_size))
        
        # Codes size (4 bytes, uint32, big-endian)
        header.extend(struct.pack('>I', codes_size))
        
        # Padding bits (1 byte) - los últimos 3 bytes son para padding info
        header.append(padding_bits)
        header.extend(b'\x00\x00\x00')  # 3 bytes de padding (llenar a 20)
        
        return bytes(header)
    
    @staticmethod
    def _bits_to_bytes(bits: str) -> bytes:
        """
        Convierte una cadena de bits a bytes.
        
        Args:
            bits: Cadena de '0' y '1'
            
        Returns:
            Datos como bytes
        """
        # Calcular padding necesario
        padding_bits = (8 - len(bits) % 8) % 8
        bits_padded = bits + '0' * padding_bits
        
        # Convertir a bytes
        byte_array = bytearray()
        for i in range(0, len(bits_padded), 8):
            byte_str = bits_padded[i:i+8]
            byte_value = int(byte_str, 2)
            byte_array.append(byte_value)
        
        return bytes(byte_array)
