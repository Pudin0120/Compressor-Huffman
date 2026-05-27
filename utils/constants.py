"""
Módulo utils: constantes

Define todas las constantes usadas en la aplicación.

Autor: Huffman Compressor PRO
Licencia: MIT
"""

# Información de la aplicación
APP_NAME = "Huffman Compressor PRO"
APP_VERSION = "1.0.0"
APP_AUTHOR = "Software Engineering Team"
APP_DESCRIPTION = "Professional Huffman Compression Application for Desktop"

# Extensiones de archivos
FILE_EXTENSION_TXT = ".txt"
FILE_EXTENSION_HUFF = ".huff"

# Formato del archivo .huff
MAGIC_BYTES = b'HUFF'
FILE_VERSION = 1
HEADER_SIZE = 20  # bytes para metadata antes de los datos

# Tamaños máximos
MAX_FILE_SIZE = 100 * 1024 * 1024  # 100 MB
MIN_FILE_SIZE = 1  # 1 byte

# Codificación
DEFAULT_ENCODING = 'utf-8'
BINARY_ENCODING = 'latin-1'  # Para leer bytes como caracteres

# UI Tkinter
WINDOW_WIDTH = 1200
WINDOW_HEIGHT = 800
WINDOW_MIN_WIDTH = 800
WINDOW_MIN_HEIGHT = 600
PADDING = 10

# Colores (tema profesional)
COLOR_PRIMARY = "#2C3E50"
COLOR_SECONDARY = "#34495E"
COLOR_SUCCESS = "#27AE60"
COLOR_ERROR = "#E74C3C"
COLOR_WARNING = "#F39C12"
COLOR_INFO = "#3498DB"
COLOR_BG = "#ECF0F1"
COLOR_FG = "#2C3E50"

# Tipografía
FONT_FAMILY = "Segoe UI"
FONT_SIZE_NORMAL = 10
FONT_SIZE_LARGE = 12
FONT_SIZE_TITLE = 14
FONT_SIZE_SMALL = 9

# Mensajes
MSG_SUCCESS_COMPRESSION = "✓ Archivo comprimido exitosamente"
MSG_SUCCESS_DECOMPRESSION = "✓ Archivo descomprimido exitosamente"
MSG_ERROR_FILE_NOT_FOUND = "✗ Archivo no encontrado"
MSG_ERROR_INVALID_FORMAT = "✗ Formato de archivo inválido"
MSG_ERROR_EMPTY_FILE = "✗ El archivo está vacío"
MSG_ERROR_READ_FILE = "✗ Error al leer el archivo"
MSG_ERROR_WRITE_FILE = "✗ Error al escribir el archivo"
MSG_ERROR_COMPRESSION = "✗ Error durante la compresión"
MSG_ERROR_DECOMPRESSION = "✗ Error durante la descompresión"

# Validaciones
SPECIAL_CHARS_DISPLAY = {
    '\n': '\\n',
    '\t': '\\t',
    '\r': '\\r',
    ' ': '·',  # punto para mostrar espacios
}
