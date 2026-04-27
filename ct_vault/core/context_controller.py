"""KVTC Context Controller - Top/Middle/Bottom Sandwich Strategy"""

import logging
from typing import Dict, Any

logger = logging.getLogger(__name__)


class KVTCContextController:
    """
    Controls KVTC Sandwich Strategy:
    - Top (Sink): System prompts, metadata (lossless)
    - Middle: Historical context (aggressive compression)
    - Bottom (Window): Recent/critical data (lossless)
    """

    def __init__(self, sink_size: int = 800, window_size: int = 1500):
        """
        Initialize controller.
        
        Args:
            sink_size: Characters to preserve at top
            window_size: Characters to preserve at bottom
        """
        self.sink_size = sink_size
        self.window_size = window_size

    def analyze_context(self, text: str) -> Dict[str, Any]:
        """
        Analyze context layers.
        
        Args:
            text: Full context text
            
        Returns:
            Dict with layer analysis
        """
        total = len(text)
        
        return {
            'total_length': total,
            'sink_length': min(self.sink_size, total),
            'window_length': min(self.window_size, total),
            'middle_length': max(0, total - self.sink_size - self.window_size),
            'sandwich_applicable': total > (self.sink_size + self.window_size),
        }
