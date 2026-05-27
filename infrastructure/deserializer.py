"""
Módulo infrastructure: deserializer

Deserializa datos del formato binario .huff.

Autor: Huffman Compressor PRO
Licencia: MIT
"""

import struct
import json
from typing import Dict, Tuple
from utils.constants import MAGIC_BYTES, FILE_VERSION, HEADER_SIZE
from utils.exceptions import InvalidHuffmanFile, DeserializationError


class HuffmanDeserializer:
    """
    Deserializa un archivo .huff a componentes originales.
    
    Realiza validaciones y recupera la tabla de códigos y datos comprimidos.
    """
    
    @staticmethod
    def deserialize(file_data: bytes) -> Tuple[str, Dict[str, str], int]:
        """
        Deserializa datos de un archivo .huff.
        
        Args:
            file_data: Datos binarios del archivo .huff
            
        Returns:
            Tupla (compressed_bits, codes_dict, original_size)
            
        Raises:
            InvalidHuffmanFile: Si el archivo está corrupto
        """
        try:
            if len(file_data) < HEADER_SIZE:
                raise InvalidHuffmanFile("Archivo .huff demasiado pequeno")
            
            # Parsear header
            header = file_data[:HEADER_SIZE]
            original_size, codes_size, padding_bits = \
                HuffmanDeserializer._parse_header(header)
            
            # Validar magic bytes
            if header[:4] != MAGIC_BYTES:
                raise InvalidHuffmanFile("Magic bytes invalidos")
            
            # Validar versión
            if header[4] != FILE_VERSION:
                raise InvalidHuffmanFile(f"Version de archivo no soportada: {header[4]}")
            
            # Extraer tabla de códigos (JSON)
            codes_start = HEADER_SIZE
            codes_end = codes_start + codes_size
            
            if codes_end > len(file_data):
                raise InvalidHuffmanFile("Tamano de codes invalido")
            
            codes_json = file_data[codes_start:codes_end].decode('utf-8')
            codes = json.loads(codes_json)
            
            # Extraer datos comprimidos (binarios)
            data_start = codes_end
            # El resto del archivo son datos comprimidos
            compressed_data = file_data[data_start:]
            
            # Convertir bytes a bits
            compressed_bits = HuffmanDeserializer._bytes_to_bits(
                compressed_data,
                padding_bits
            )
            
            return compressed_bits, codes, original_size
        
        except (struct.error, json.JSONDecodeError, UnicodeDecodeError) as e:
            raise DeserializationError(f"Error parsing archivo .huff: {str(e)}")
        except InvalidHuffmanFile:
            raise
        except Exception as e:
            raise DeserializationError(f"Error desconocido: {str(e)}")
    
    @staticmethod
    def _parse_header(header: bytes) -> Tuple[int, int, int]:
        """
        Parsea el header de 20 bytes.
        
        Estructura:
        0-3:   Magic (HUFF)
        4:     Version
        5-7:   Reserved
        8-11:  Original Size (uint32)
        12-15: Codes Size (uint32)
        16:    Padding Bits (byte)
        17-19: Reserved (3 bytes)
        
        Args:
            header: Primeros 20 bytes del archivo
            
        Returns:
            Tupla (original_size, codes_size, padding_bits)
        """
        if len(header) != 20:
            raise InvalidHuffmanFile("Header debe tener exactamente 20 bytes")
        
        # Offset 8: original_size (4 bytes, uint32, big-endian)
        original_size = struct.unpack('>I', header[8:12])[0]
        
        # Offset 12: codes_size (4 bytes, uint32, big-endian)
        codes_size = struct.unpack('>I', header[12:16])[0]
        
        # Offset 16: padding_bits (1 byte)
        padding_bits = header[16]
        
        return original_size, codes_size, padding_bits
    
    @staticmethod
    def _bytes_to_bits(data: bytes, padding_bits: int) -> str:
        """
        Convierte bytes a cadena de bits, removiendo padding.
        
        Args:
            data: Datos binarios
            padding_bits: Numero de bits de relleno al final
            
        Returns:
            Cadena de bits sin padding
        """
        bits = ''.join(format(byte, '08b') for byte in data)
        
        # Remover padding
        if padding_bits > 0:
            bits = bits[:-padding_bits]
        
        return bits
