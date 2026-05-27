"""
Módulo presentation/widgets: __init__.py

Exporta widgets de presentación.
"""

from presentation.widgets.compression_tab import CompressionTab
from presentation.widgets.decompression_tab import DecompressionTab
from presentation.widgets.statistics_panel import StatisticsPanel
from presentation.widgets.tree_viewer import TreeViewerPanel

__all__ = [
    "CompressionTab",
    "DecompressionTab",
    "StatisticsPanel",
    "TreeViewerPanel",
]
