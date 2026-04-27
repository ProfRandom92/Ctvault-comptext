"""MemPalace Loci System - Hierarchical knowledge organization"""

import re
import logging
from typing import Dict, Optional, List

logger = logging.getLogger(__name__)

# Loci syntax: [[Palace:Wing:Room:Drawer]]
LOCI_PATTERN = re.compile(r'\[\[([^:]+):([^:]+):([^:]+):?([^\]]*)\]\]')


class LociSystem:
    """
    Hierarchical memory system inspired by the Method of Loci.
    
    Structure:
    - Palace: Top-level project or collection
    - Wing: Thematic area within a palace
    - Room: Specific topic within a wing
    - Drawer: Individual item or reference
    
    Example: [[ProjectAlpha:AI:NLP:TokenOptimization]]
    """

    @staticmethod
    def parse_loci_syntax(text: str) -> Optional[Dict[str, str]]:
        """
        Parse [[Palace:Wing:Room:Drawer]] syntax from text.
        
        Args:
            text: Text containing loci syntax
            
        Returns:
            Dict with palace, wing, room, drawer keys, or None if not found
        """
        match = LOCI_PATTERN.search(text)
        if not match:
            return None
        
        return {
            'palace': match.group(1).strip(),
            'wing': match.group(2).strip(),
            'room': match.group(3).strip(),
            'drawer': match.group(4).strip() if match.group(4) else None,
        }

    @staticmethod
    def extract_all_loci(text: str) -> List[Dict[str, str]]:
        """
        Extract all loci references from text.
        
        Args:
            text: Text to search
            
        Returns:
            List of loci dicts
        """
        loci_list = []
        for match in LOCI_PATTERN.finditer(text):
            loci_list.append({
                'palace': match.group(1).strip(),
                'wing': match.group(2).strip(),
                'room': match.group(3).strip(),
                'drawer': match.group(4).strip() if match.group(4) else None,
                'raw': match.group(0),
            })
        return loci_list

    @staticmethod
    def format_loci(palace: str, wing: str, room: str, drawer: str = None) -> str:
        """
        Format loci into [[Palace:Wing:Room:Drawer]] syntax.
        
        Args:
            palace: Palace name
            wing: Wing name
            room: Room name
            drawer: Optional drawer name
            
        Returns:
            Formatted loci string
        """
        if drawer:
            return f"[[{palace}:{wing}:{room}:{drawer}]]"
        return f"[[{palace}:{wing}:{room}]]"

    @staticmethod
    def validate_loci(loci: Dict[str, str]) -> bool:
        """
        Validate loci dictionary.
        
        Args:
            loci: Loci dict to validate
            
        Returns:
            True if valid, False otherwise
        """
        required_keys = {'palace', 'wing', 'room'}
        if not all(key in loci for key in required_keys):
            return False
        
        # Ensure non-empty strings
        if not all(loci.get(key) for key in required_keys):
            return False
        
        return True

    @staticmethod
    def get_hierarchy_level(loci: Dict[str, str]) -> int:
        """
        Get hierarchy level of a loci reference.
        
        Args:
            loci: Loci dict
            
        Returns:
            1=Palace, 2=Wing, 3=Room, 4=Drawer
        """
        if loci.get('drawer'):
            return 4
        return 3

    @staticmethod
    def get_parent_loci(loci: Dict[str, str]) -> Optional[Dict[str, str]]:
        """
        Get parent loci (one level up).
        
        Args:
            loci: Loci dict
            
        Returns:
            Parent loci dict or None if at palace level
        """
        if loci.get('drawer'):
            return {
                'palace': loci['palace'],
                'wing': loci['wing'],
                'room': loci['room'],
                'drawer': None,
            }
        elif loci['room']:
            return {
                'palace': loci['palace'],
                'wing': loci['wing'],
                'room': None,
                'drawer': None,
            }
        else:
            return None
