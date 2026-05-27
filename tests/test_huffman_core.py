"""
Huffman Compressor PRO - Pruebas básicas

Suite de pruebas para validar el funcionamiento del algoritmo.

Autor: Software Engineering Team
"""

import sys
from pathlib import Path

# Agregar raíz del proyecto al path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from domain.huffman_node import HuffmanNode
from domain.huffman_tree import HuffmanTree
from core.huffman_compressor import HuffmanCompressor
from core.huffman_decompressor import HuffmanDecompressor
from core.frequency_analyzer import FrequencyAnalyzer
from infrastructure.serializer import HuffmanSerializer
from infrastructure.deserializer import HuffmanDeserializer
from utils.metrics import (
    calculate_entropy,
    calculate_average_code_length,
    get_compression_statistics,
)


def test_huffman_node():
    """Test para la entidad HuffmanNode."""
    print("Test: HuffmanNode")
    
    # Crear nodos
    leaf1 = HuffmanNode(char='a', freq=5)
    leaf2 = HuffmanNode(char='b', freq=3)
    internal = HuffmanNode(char=None, freq=8, left=leaf1, right=leaf2)
    
    # Verificar propiedades
    assert leaf1.is_leaf()
    assert internal.is_internal()
    # Nota: leaf1 > leaf2 porque tiene mayor frecuencia
    assert leaf2 < leaf1  # leaf2 tiene menor frecuencia
    assert leaf2.char == 'b'
    
    print("  [OK] HuffmanNode funcionando correctamente\n")


def test_frequency_analyzer():
    """Test para el analizador de frecuencias."""
    print("Test: FrequencyAnalyzer")
    
    text = "hola hola mundo"
    freq = FrequencyAnalyzer.analyze(text)
    
    assert 'h' in freq
    assert freq['h'] == 2
    unique_chars = len(FrequencyAnalyzer.get_unique_chars(text))
    print(f"  Texto: '{text}'")
    print(f"  Caracteres unicos encontrados: {unique_chars}")
    print(f"  Frecuencias: {freq}")
    print("  [OK] Analisis de frecuencias correcto\n")


def test_compression_decompression():
    """Test para compresión y descompresión."""
    print("Test: Compresión/Descompresión")
    
    texts = [
        "hola",
        "aaabbbcc",
        "The quick brown fox",
        "a" * 100,
    ]
    
    for original_text in texts:
        # Comprimir
        compressor = HuffmanCompressor()
        compressed_bits, codes, tree = compressor.compress(original_text)
        
        # Descomprimir
        decompressed_text = HuffmanDecompressor.decompress(compressed_bits, tree)
        
        # Validar
        assert decompressed_text == original_text, \
            f"Error: '{original_text}' != '{decompressed_text}'"
        
        print(f"  [OK] '{original_text}' -> Comprimido -> Descomprimido [OK]")
    
    print("  [OK] Compresion/descompresion funcionando\n")


def test_huffman_tree():
    """Test para el árbol de Huffman."""
    print("Test: HuffmanTree")
    
    text = "mississippi"
    compressor = HuffmanCompressor()
    compressed_bits, codes, tree = compressor.compress(text)
    
    print(f"  Texto: '{text}'")
    print(f"  Altura del árbol: {tree.get_height()}")
    print(f"  Nodos totales: {tree.get_total_nodes()}")
    print(f"  Caracteres únicos: {len(tree.get_all_leaves())}")
    print(f"  Tabla de códigos: {codes}")
    
    assert tree.root is not None
    assert len(codes) == len(set(text))
    
    print("  [OK] Arbol de Huffman generado correctamente\n")


def test_serialization():
    """Test para serialización."""
    print("Test: Serialización/Deserialización")
    
    original_text = "hello world"
    
    # Comprimir
    compressor = HuffmanCompressor()
    compressed_bits, codes, tree = compressor.compress(original_text)
    
    # Serializar
    serialized = HuffmanSerializer.serialize(compressed_bits, codes, original_text)
    
    # Deserializar
    deserialized_bits, deserialized_codes, original_size = \
        HuffmanDeserializer.deserialize(serialized)
    
    # Validar
    assert original_size == len(original_text)
    assert deserialized_bits == compressed_bits
    assert deserialized_codes == codes
    
    print(f"  Tamaño original: {len(original_text)} bytes")
    print(f"  Tamaño serializado: {len(serialized)} bytes")
    print("  [OK] Serializacion correcta\n")


def test_metrics():
    """Test para cálculo de métricas."""
    print("Test: Métricas")
    
    original_text = "aaabbbccc"
    
    # Comprimir
    compressor = HuffmanCompressor()
    compressed_bits, codes, tree = compressor.compress(original_text)
    
    # Calcular métricas
    analyzer = FrequencyAnalyzer()
    frequencies = analyzer.analyze(original_text)
    
    entropy = calculate_entropy(frequencies)
    avg_length = calculate_average_code_length(codes, frequencies)
    stats = get_compression_statistics(original_text, compressed_bits, codes)
    
    print(f"  Texto: '{original_text}'")
    print(f"  Entropía: {entropy:.4f} bits")
    print(f"  Longitud media: {avg_length:.4f} bits")
    print(f"  Ratio de compresión: {stats['compression_ratio']:.2f}%")
    print(f"  Ahorro de espacio: {stats['space_savings']:.2f}%")
    
    assert entropy > 0
    assert avg_length > 0
    
    print("  [OK] Metricas calculadas correctamente\n")


def run_all_tests():
    """Ejecuta todos los tests."""
    print("=" * 60)
    print("HUFFMAN COMPRESSOR PRO - SUITE DE PRUEBAS")
    print("=" * 60 + "\n")
    
    try:
        test_huffman_node()
        test_frequency_analyzer()
        test_compression_decompression()
        test_huffman_tree()
        test_serialization()
        test_metrics()
        
        print("=" * 60)
        print("[OK] TODOS LOS TESTS PASARON EXITOSAMENTE")
        print("=" * 60)
        return 0
    
    except AssertionError as e:
        print(f"\n[FAILED] TEST FALLIDO: {e}")
        return 1
    except Exception as e:
        print(f"\n[ERROR] ERROR: {e}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    exit_code = run_all_tests()
    sys.exit(exit_code)
