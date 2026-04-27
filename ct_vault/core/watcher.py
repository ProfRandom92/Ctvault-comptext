"""File Watcher - Monitors directory for changes and extracts links"""

import re
import logging
import asyncio
from pathlib import Path
from typing import List, Dict, Optional
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler, FileModifiedEvent

logger = logging.getLogger(__name__)

WIKI_LINK_PATTERN = re.compile(r'\[\[([^\]]+)\]\]')


class LinkExtractor:
    """Extract wiki-style links from markdown"""

    @staticmethod
    def extract_wiki_links(text: str) -> List[str]:
        """Extract [[Link]] patterns"""
        return [match.group(1) for match in WIKI_LINK_PATTERN.finditer(text)]


class FileWatcher(FileSystemEventHandler):
    """Watch directory for file changes"""

    def __init__(self, callback=None):
        """Initialize watcher"""
        self.callback = callback
        self.extractor = LinkExtractor()

    def on_modified(self, event: FileModifiedEvent):
        """Handle file modification"""
        if event.is_directory:
            return
        
        if event.src_path.endswith('.md'):
            logger.debug(f"Modified: {event.src_path}")
            if self.callback:
                asyncio.create_task(self.callback(event.src_path))

    def on_created(self, event):
        """Handle file creation"""
        if event.is_directory:
            return
        
        if event.src_path.endswith('.md'):
            logger.debug(f"Created: {event.src_path}")
            if self.callback:
                asyncio.create_task(self.callback(event.src_path))
