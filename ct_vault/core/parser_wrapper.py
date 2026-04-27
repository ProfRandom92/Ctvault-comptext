"""Wrapper for CompText V5 Parser integration"""

import logging
from typing import Optional, List

logger = logging.getLogger(__name__)

try:
    from comptext_codex.parser_v5 import CompTextParserV5
    COMPTEXT_AVAILABLE = True
except ImportError:
    COMPTEXT_AVAILABLE = False
    logger.warning("CompText V5 not installed. Install with: pip install comptext-codex")


class ParserAdapter:
    """Thin wrapper around CompText V5 parser"""

    def __init__(self):
        """Initialize parser"""
        if not COMPTEXT_AVAILABLE:
            raise ImportError("CompText V5 not available. Install comptext-codex")
        
        self.parser = CompTextParserV5()
        logger.info("CompText V5 parser initialized")

    def encode(self, command: str, language: Optional[str] = None, 
               modifiers: Optional[List[str]] = None, task: Optional[str] = None) -> str:
        """Encode natural language to CompText V5"""
        return self.parser.encode(command, language, modifiers, task)

    def parse(self, v5_command: str):
        """Parse CompText V5 command"""
        return self.parser.parse(v5_command)

    def calculate_reduction(self, natural: str, compressed: str) -> dict:
        """Calculate token reduction metrics"""
        return self.parser.calculate_token_reduction(natural, compressed)
