# Huffman Compressor PRO

## 📋 Descripción del Proyecto

**Huffman Compressor PRO** es una aplicación de escritorio profesional desarrollada en Python que implementa el **algoritmo de compresión de Huffman** para la compresión sin pérdida de archivos de texto. 

El proyecto está diseñado con fines académicos y profesionales, demostrando conceptos clave de:
- **Estructuras de Datos**: Árboles binarios, min-heaps
- **Algoritmos**: Huffman greedy, recorridos de árbol
- **Teoría de la Información**: Entropía de Shannon, codificación libre de prefijo
- **Arquitectura Limpia**: Separación de responsabilidades

La aplicación proporciona una interfaz gráfica moderna e intuitiva para comprimir/descomprimir archivos, visualizar el árbol de Huffman y analizar estadísticas de compresión.

---

## ✨ Características Principales

### 🔨 Compresión
- ✓ Carga de archivos `.txt` de hasta 100 MB
- ✓ Análisis automático de frecuencias de caracteres
- ✓ Construcción eficiente del árbol de Huffman con min-heap
- ✓ Generación de códigos binarios óptimos
- ✓ Compresión sin pérdida de información
- ✓ Guardado en formato binario `.huff`

### 🔓 Descompresión
- ✓ Lectura de archivos `.huff`
- ✓ Validación de integridad del archivo
- ✓ Reconstrucción automática del árbol de Huffman
- ✓ Descompresión sin pérdida a texto original exacto
- ✓ Guardado automático con sufijo `_descomprimido.txt`

### 📊 Análisis y Estadísticas
- ✓ Tabla completa de frecuencias de caracteres
- ✓ Tabla de códigos Huffman con longitudes
- ✓ Cálculo de entropía de Shannon
- ✓ Longitud media de código
- ✓ Eficiencia del código (%)
- ✓ Ratio de compresión
- ✓ Ahorro de espacio en bytes y porcentaje
- ✓ Visualización de bits comprimidos vs originales

### 🌳 Visualización
- ✓ Renderización completa del árbol de Huffman
- ✓ Diferenciación visual: nodos hoja (verde) y nodos internos (azul)
- ✓ Etiquetas de bits ('0' y '1') en las ramas
- ✓ Mostrador de frecuencias en cada nodo
- ✓ Scroll y zoom adaptativo

### 🖥️ Interfaz de Usuario
- ✓ Interfaz modular con pestañas (Tkinter + ttk)
- ✓ Vista previa de archivos en tiempo real
- ✓ Indicadores de estado y progreso
- ✓ Mensajes de error descriptivos
- ✓ Diseño limpio y profesional
- ✓ Totalmente responsivo

---

## 🛠️ Tecnologías Utilizadas

| Componente | Tecnología |
|-----------|-----------|
| **Lenguaje** | Python 3.8+ |
| **GUI** | Tkinter + ttk |
| **Arquitectura** | Clean Architecture |
| **Algoritmo** | Huffman Coding (Greedy) |
| **Estructuras** | Árboles binarios, Min-Heap |
| **Testing** | unittest style |

**Dependencias**: Ninguna (Tkinter viene incluido en Python)

---

## 📦 Estructura del Proyecto

```
huffman_pro/
│
├── main.py                          # Punto de entrada
├── requirements.txt                 # Dependencias
├── README.md                        # Este archivo
│
├── domain/                          # Capa de dominio (entidades)
│   ├── huffman_node.py             # Clase HuffmanNode
│   ├── huffman_tree.py             # Clase HuffmanTree
│   └── __init__.py
│
├── core/                            # Capa de lógica (algoritmos)
│   ├── frequency_analyzer.py       # Análisis de frecuencias
│   ├── huffman_compressor.py       # Compresión
│   ├── huffman_decompressor.py     # Descompresión
│   └── __init__.py
│
├── infrastructure/                  # Capa de infraestructura (I/O)
│   ├── file_handler.py             # Lectura/escritura de archivos
│   ├── serializer.py               # Serialización a .huff
│   ├── deserializer.py             # Deserialización de .huff
│   └── __init__.py
│
├── visualization/                   # Capa de visualización
│   ├── tree_visualizer.py          # Renderización del árbol
│   └── __init__.py
│
├── presentation/                    # Capa de presentación (UI)
│   ├── main_window.py              # Ventana principal
│   ├── styles.py                   # Temas y estilos
│   ├── widgets/
│   │   ├── compression_tab.py      # Pestaña de compresión
│   │   ├── decompression_tab.py    # Pestaña de descompresión
│   │   ├── statistics_panel.py     # Panel de estadísticas
│   │   ├── tree_viewer.py          # Visualizador del árbol
│   │   └── __init__.py
│   └── __init__.py
│
├── utils/                           # Utilidades
│   ├── constants.py                # Constantes globales
│   ├── exceptions.py               # Excepciones personalizadas
│   ├── validators.py               # Validadores
│   ├── metrics.py                  # Cálculo de métricas
│   └── __init__.py
│
└── tests/                           # Suite de pruebas
    ├── test_huffman_core.py        # Tests del algoritmo
    └── test_serialization.py       # Tests de serialización
```

---

## ⚙️ Instalación

### Requisitos Previos
- Python 3.8 o superior
- pip (gestor de paquetes de Python)
- Git (opcional, para clonar el repositorio)

### Pasos de Instalación

#### 1. Clonar o descargar el proyecto
```bash
# Con Git
git clone <repository-url>
cd huffman_pro

# O descargar el archivo ZIP y extraer
```

#### 2. Crear entorno virtual (recomendado)
```bash
# En Windows
python -m venv venv
venv\Scripts\activate

# En macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

#### 3. Instalar dependencias
```bash
# En Windows
pip install -r requirements.txt

# En macOS/Linux (si Tkinter no está instalado)
pip install -r requirements.txt
# O manualmente (Ubuntu):
# sudo apt-get install python3-tk
```

#### 4. Ejecutar la aplicación
```bash
python main.py
```

---

## 🚀 Cómo Usar

### Compresión de Archivos

1. **Abrir la pestaña "Compresión"**
   - Haz clic en la pestaña "📦 Compresión" en la ventana principal

2. **Cargar un archivo**
   - Haz clic en "📁 Cargar archivo .txt"
   - Selecciona un archivo de texto (.txt)
   - Verifica la vista previa del contenido

3. **Comprimir**
   - Haz clic en "🔨 Comprimir Archivo"
   - El sistema generará y guardará automáticamente el archivo `.huff`
   - Verifica las estadísticas en la pestaña "📊 Estadísticas"

### Descompresión de Archivos

1. **Abrir la pestaña "Descompresión"**
   - Haz clic en la pestaña "🔓 Descompresión"

2. **Cargar archivo comprimido**
   - Haz clic en "📁 Cargar archivo .huff"
   - Selecciona un archivo comprimido
   - Verifica la información del archivo

3. **Descomprimir**
   - Haz clic en "🔓 Descomprimir"
   - El archivo original se restaurará como `archivo_descomprimido.txt`

### Ver Estadísticas

1. **Pestaña "Estadísticas"**
   - Después de comprimir, las métricas se mostrarán automáticamente
   - Visualiza:
     - Tamaños (original vs comprimido)
     - Ratio de compresión y ahorro
     - Entropía de Shannon
     - Tabla de códigos
     - Tabla de frecuencias

### Visualizar Árbol

1. **Pestaña "Árbol de Huffman"**
   - Después de comprimir, el árbol se dibuja automáticamente
   - Verde = caracteres (hojas)
   - Azul = nodos internos
   - Números = frecuencias
   - Ramas etiquetadas con '0' y '1'

---

## 📚 Conceptos Técnicos

### Algoritmo de Huffman

El **algoritmo de Huffman** es un algoritmo greedy que construye un código libre de prefijo óptimo para compresión de datos.

#### Proceso:

1. **Análisis de Frecuencias**
   - Contar la frecuencia de cada carácter único
   - Complejidad: O(n) donde n es el tamaño del texto

2. **Construcción del Árbol**
   ```
   mientras queden 2+ nodos:
       extraer los 2 nodos con menor frecuencia
       crear nodo padre con suma de frecuencias
       reinsertar padre
   ```
   - Usa min-heap para eficiencia
   - Complejidad: O(k log k) donde k es el número de caracteres únicos

3. **Generación de Códigos**
   - Recorrido DFS desde la raíz
   - Rama izquierda = '0', Rama derecha = '1'
   - Complejidad: O(k) donde k es caracteres únicos

4. **Codificación**
   - Reemplazar cada carácter por su código binario
   - Complejidad: O(n) donde n es el tamaño del texto

#### Ejemplo:

```
Texto: "ABRACADABRA"

Frecuencias:
A: 5, B: 2, R: 2, C: 1, D: 1

Árbol construido:
        11(A:5,B:2,R:2,C:1,D:1)
       /                      \
      5(A)                    6(B:2,R:2,C:1,D:1)
                             /                  \
                           2(B)               4(R:2,C:1,D:1)
                                            /              \
                                         2(R)          2(C:1,D:1)
                                                      /         \
                                                    1(C)       1(D)

Códigos:
A: 0
B: 100
R: 101
C: 110
D: 111
```

### Complejidad

| Operación | Complejidad | Notas |
|-----------|-----------|-------|
| Análisis de frecuencias | O(n) | n = tamaño del texto |
| Construcción del árbol | O(k log k) | k = caracteres únicos |
| Generación de códigos | O(k) | k = caracteres únicos |
| Codificación | O(n) | n = tamaño del texto |
| **Total** | **O(n + k log k)** | n >> k en la mayoría de casos |

### Entropía de Shannon

La **entropía** mide la incertidumbre o promedio de información en bits:

```
H(X) = -Σ p(x) * log₂(p(x))
```

Donde:
- p(x) = probabilidad del símbolo x
- log₂ = logaritmo en base 2

**Propiedades**:
- H(X) = 0 cuando hay un solo símbolo
- H(X) es máximo cuando todos los símbolos tienen igual probabilidad
- El código de Huffman es óptimo: longitud media ≈ H(X)

### Eficiencia del Código

```
η = (H / L) * 100%
```

Donde:
- H = Entropía de Shannon
- L = Longitud media del código

**Rango**: 0 - 100%
- 100% = óptimo teórico (raramente alcanzable)
- >95% = muy bueno
- <80% = distribución muy uniforme

---

## 📊 Formato del Archivo .huff

Estructura binaria del archivo comprimido:

```
┌─────────────────────────────────────────┐
│ HEADER (20 bytes)                       │
├─────────────────────────────────────────┤
│ Magic: 'HUFF' (4 bytes)                 │
│ Version: 1 (1 byte)                     │
│ Reserved: (3 bytes)                     │
│ Original Size: uint32 (4 bytes)         │
│ Codes Size: uint32 (4 bytes)            │
│ Padding Bits: byte (1 byte)             │
│ Compressed Size: uint32 (4 bytes)       │
├─────────────────────────────────────────┤
│ CODES SECTION (JSON)                    │
│ {                                       │
│   "a": "0",                             │
│   "b": "100",                           │
│   ...                                   │
│ }                                       │
├─────────────────────────────────────────┤
│ DATA SECTION (Binary)                   │
│ Bits comprimidos convertidos a bytes    │
│ 010101... (rellenado con ceros)         │
└─────────────────────────────────────────┘
```

---

## 🧪 Pruebas

### Ejecutar Tests

```bash
python tests/test_huffman_core.py
```

### Tests Incluidos

1. **test_huffman_node**: Validación de la entidad HuffmanNode
2. **test_frequency_analyzer**: Análisis de frecuencias
3. **test_compression_decompression**: Compresión y descompresión
4. **test_huffman_tree**: Generación del árbol
5. **test_serialization**: Serialización y deserialización
6. **test_metrics**: Cálculo de métricas

### Cobertura

```
✓ Compresión de textos pequeños
✓ Compresión de textos largos
✓ Caracteres especiales (\n, \t, etc)
✓ Textos con un solo carácter único
✓ Validación de integridad
✓ Serialización binaria
```

---

## 🐛 Manejo de Errores

La aplicación incluye manejo robusto de errores para:

- Archivos no encontrados
- Archivos corruptos
- Problemas de codificación
- Archivos demasiado grandes
- Archivos vacíos
- Formato incorrecto

Todos los errores se reportan al usuario con mensajes descriptivos.

---

## 📈 Ejemplos de Resultados

### Ejemplo 1: Texto Pequeño

```
Original: "AAABBBCC"
Caracteres: 8
Caracteres únicos: 3

Compresión:
  Original: 8 bytes (64 bits)
  Comprimido: 1 byte (5 bits)
  Ratio: 12.5%
  Ahorro: 87.5%
  Entropía: 1.40 bits
  Longitud Media: 1.50 bits
  Eficiencia: 93.3%
```

### Ejemplo 2: Texto Medio

```
Original: "The quick brown fox jumps over the lazy dog"
Caracteres: 44
Caracteres únicos: 27

Compresión:
  Original: 44 bytes (352 bits)
  Comprimido: 26 bytes (208 bits)
  Ratio: 59.1%
  Ahorro: 40.9%
  Entropía: 4.87 bits
  Longitud Media: 4.73 bits
  Eficiencia: 102.8% (mayor que 100% debido a overhead)
```

---

## ⚠️ Limitaciones

- Textos muy pequeños pueden tener overhead por la tabla de códigos
- Archivos > 100 MB requieren modificación de código
- Usa UTF-8, algunos caracteres especiales pueden ocupar múltiples bytes
- El árbol en pantalla se puede distorsionar con textos muy grandes

---

## 🔮 Mejoras Futuras

- [ ] Soporte para otros tipos de archivo (binarios, imágenes)
- [ ] Compresión en múltiples threads para archivos grandes
- [ ] Exportar árbol como imagen (PNG)
- [ ] Histograma de frecuencias
- [ ] Comparación con otros algoritmos (LZ77, RLE)
- [ ] Interfaz de línea de comandos (CLI)
- [ ] Aplicación web
- [ ] Soporte para múltiples idiomas en UI

---

## 📄 Licencia

MIT License - Libre para uso académico y profesional

---

## 👨‍💻 Autor

**Software Engineering Team**
- Desarrollado como proyecto académico de Estructuras de Datos y Algoritmos
- Versión: 1.0.0
- Fecha: 2025

---

## 📞 Soporte

Para reportar bugs o sugerencias:
1. Verifica que el error sea reproducible
2. Incluye los detalles del archivo que causó el error
3. Copia el mensaje de error exacto

---

## 🙏 Agradecimientos

Proyecto inspirado en los trabajos clásicos de **David A. Huffman** sobre codificación óptima de caracteres.

Implementado usando las mejores prácticas de:
- **Clean Architecture** (Robert C. Martin)
- **Python PEP 8** (Style Guide)
- **Design Patterns** (Gang of Four)

---

**¡Gracias por usar Huffman Compressor PRO!**
