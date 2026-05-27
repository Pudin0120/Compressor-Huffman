"""
Módulo presentation: styles

Define temas y estilos para la interfaz gráfica.

Autor: Huffman Compressor PRO
Licencia: MIT
"""

from tkinter import ttk
from utils.constants import (
    COLOR_PRIMARY,
    COLOR_SECONDARY,
    COLOR_SUCCESS,
    COLOR_ERROR,
    COLOR_BG,
    FONT_FAMILY,
    FONT_SIZE_NORMAL,
    FONT_SIZE_LARGE,
    FONT_SIZE_TITLE,
)


def configure_styles():
    """
    Configura los estilos para todos los widgets ttk.
    """
    style = ttk.Style()
    
    # Tema base
    style.theme_use('clam')
    
    # Colores base
    style.configure('TFrame', background=COLOR_BG)
    style.configure('TLabel', background=COLOR_BG, foreground=COLOR_PRIMARY)
    style.configure('TButton', font=(FONT_FAMILY, FONT_SIZE_NORMAL))
    
    # Botones primarios
    style.configure(
        'Primary.TButton',
        font=(FONT_FAMILY, FONT_SIZE_NORMAL, 'bold'),
        padding=10
    )
    
    # Labels de título
    style.configure(
        'Title.TLabel',
        font=(FONT_FAMILY, FONT_SIZE_TITLE, 'bold'),
        foreground=COLOR_PRIMARY
    )
    
    # Labels de subtítulo
    style.configure(
        'Subtitle.TLabel',
        font=(FONT_FAMILY, FONT_SIZE_LARGE, 'bold'),
        foreground=COLOR_SECONDARY
    )
    
    # Frames de contenido
    style.configure(
        'Content.TFrame',
        background='white',
        relief='flat',
        borderwidth=1
    )
    
    # Entrada de texto
    style.configure(
        'TEntry',
        padding=5,
        font=(FONT_FAMILY, FONT_SIZE_NORMAL)
    )
    
    # Notebook (pestañas)
    style.configure('TNotebook', background=COLOR_BG)
    style.configure('TNotebook.Tab', padding=10)
