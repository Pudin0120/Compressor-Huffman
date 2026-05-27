"""
Módulo presentation: __init__.py

Exporta componentes de presentación.
"""

from presentation.main_window import MainWindow
from presentation.styles import configure_styles

__all__ = ["MainWindow", "configure_styles"]
