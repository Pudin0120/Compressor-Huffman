"""
Huffman Compressor PRO - Pruebas de Serialización

Tests para validar el formato .huff

Autor: Software Engineering Team
"""

import sys
from pathlib import Path

project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from core.huffman_compressor import HuffmanCompressor
from infrastructure.serializer import HuffmanSerializer
from infrastructure.deserializer import HuffmanDeserializer
from core.huffman_decompressor import HuffmanDecompressor


def test_serialization_format():
    """Test del formato de serialización."""
    print("Test: Formato de Archivo .huff")
    
    original_text = "hello world"
    
    # Comprimir
    compressor = HuffmanCompressor()
    compressed_bits, codes, tree = compressor.compress(original_text)
    
    # Serializar
    serialized = HuffmanSerializer.serialize(compressed_bits, codes, original_text)
    
    print(f"  Tamaño original: {len(original_text)} bytes")
    print(f"  Tamaño serializado: {len(serialized)} bytes")
    print(f"  Primeros 20 bytes (header): {serialized[:20].hex()}")
    
    # Validar magic bytes
    assert serialized[:4] == b'HUFF', "Magic bytes incorrectos"
    print(f"  ✓ Magic bytes correctos: {serialized[:4]}")
    
    # Validar versión
    assert serialized[4] == 1, "Versión incorrecta"
    print(f"  ✓ Versión correcta: {serialized[4]}")
    
    print("  ✓ Formato de archivo correcto\n")


def test_round_trip_serialization():
    """Test completo: serializar y deserializar."""
    print("Test: Round-Trip (Serialización → Deserialización)")
    
    texts = [
        "a",
        "hello",
        "The quick brown fox jumps over the lazy dog",
        "a" * 1000,
        "\n\t especial\n",
    ]
    
    for original_text in texts:
        # Comprimir
        compressor = HuffmanCompressor()
        compressed_bits, codes, tree = compressor.compress(original_text)
        
        # Serializar
        serialized = HuffmanSerializer.serialize(compressed_bits, codes, original_text)
        
        # Deserializar
        des_bits, des_codes, orig_size = HuffmanDeserializer.deserialize(serialized)
        
        # Verificar
        assert orig_size == len(original_text)
        assert des_bits == compressed_bits
        assert des_codes == codes
        
        # Descomprimir
        final_text = HuffmanDecompressor.decompress(des_bits, tree)
        
        assert final_text == original_text
        
        print(f"  ✓ '{original_text[:30]}...' serializó/deserializó correctamente")
    
    print("  ✓ Round-trip funcionando\n")


def test_file_integrity():
    """Test de integridad del archivo."""
    print("Test: Integridad de Archivo")
    
    original_text = "corrupted file test"
    
    compressor = HuffmanCompressor()
    compressed_bits, codes, tree = compressor.compress(original_text)
    
    serialized = HuffmanSerializer.serialize(compressed_bits, codes, original_text)
    
    # Intentar deserializar datos corruptos
    corrupted = serialized[:-5] + b'\xFF\xFF\xFF\xFF\xFF'
    
    try:
        HuffmanDeserializer.deserialize(corrupted[:len(serialized)])
        print("  ⚠️  No se detectó corrupción")
    except:
        print("  ✓ Corrupción detectada correctamente\n")


if __name__ == "__main__":
    print("=" * 60)
    print("TESTS DE SERIALIZACIÓN")
    print("=" * 60 + "\n")
    
    try:
        test_serialization_format()
        test_round_trip_serialization()
        test_file_integrity()
        
        print("=" * 60)
        print("✓ TODOS LOS TESTS DE SERIALIZACIÓN PASARON")
        print("=" * 60)
    
    except Exception as e:
        print(f"\n✗ ERROR: {e}")
        import traceback
        traceback.print_exc()
