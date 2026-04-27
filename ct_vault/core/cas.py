"""Content-Addressed Store (CAS) - SHA-256 based deduplication"""

import hashlib
import logging
from pathlib import Path
from typing import Optional

logger = logging.getLogger(__name__)


class ContentAddressedStore:
    """
    SHA-256 based content storage with 100% deduplication.
    
    Every piece of content is hashed and stored only once,
    regardless of how many times it's referenced.
    """

    def __init__(self, storage_dir: Path = Path("./vault_storage")):
        """
        Initialize CAS.
        
        Args:
            storage_dir: Base directory for storing content files
        """
        self.storage_dir = Path(storage_dir)
        self.storage_dir.mkdir(parents=True, exist_ok=True)
        logger.info(f"CAS initialized: {self.storage_dir}")

    def compute_hash(self, data: bytes) -> str:
        """
        Compute SHA-256 hash of data.
        
        Args:
            data: Binary data to hash
            
        Returns:
            Hexadecimal hash string (64 characters)
        """
        return hashlib.sha256(data).hexdigest()

    async def store(self, data: bytes, metadata: dict = None) -> str:
        """
        Store data in CAS.
        
        Args:
            data: Binary content to store
            metadata: Optional metadata dict (name, mime_type, etc.)
            
        Returns:
            SHA-256 hash of stored content
        """
        hash_hex = self.compute_hash(data)
        file_path = self.storage_dir / hash_hex[:2] / hash_hex[2:]
        
        # Only write if doesn't exist (deduplication)
        if not file_path.exists():
            file_path.parent.mkdir(parents=True, exist_ok=True)
            file_path.write_bytes(data)
            logger.debug(f"Stored: {hash_hex} ({len(data)} bytes)")
        else:
            logger.debug(f"Deduplicated: {hash_hex}")
        
        return hash_hex

    async def retrieve(self, hash_hex: str) -> Optional[bytes]:
        """
        Retrieve content from CAS by hash.
        
        Args:
            hash_hex: SHA-256 hash (64 hex characters)
            
        Returns:
            Binary content or None if not found
        """
        if len(hash_hex) != 64:
            logger.warning(f"Invalid hash length: {len(hash_hex)}")
            return None
        
        file_path = self.storage_dir / hash_hex[:2] / hash_hex[2:]
        
        if file_path.exists():
            return file_path.read_bytes()
        
        logger.warning(f"Content not found: {hash_hex}")
        return None

    async def exists(self, hash_hex: str) -> bool:
        """
        Check if content exists in CAS.
        
        Args:
            hash_hex: SHA-256 hash
            
        Returns:
            True if content exists, False otherwise
        """
        file_path = self.storage_dir / hash_hex[:2] / hash_hex[2:]
        return file_path.exists()

    async def delete(self, hash_hex: str) -> bool:
        """
        Delete content from CAS.
        
        Args:
            hash_hex: SHA-256 hash
            
        Returns:
            True if deleted, False if not found
        """
        file_path = self.storage_dir / hash_hex[:2] / hash_hex[2:]
        
        if file_path.exists():
            file_path.unlink()
            logger.info(f"Deleted: {hash_hex}")
            return True
        
        return False

    async def get_stats(self) -> dict:
        """
        Get storage statistics.
        
        Returns:
            Dict with total_size, file_count, etc.
        """
        total_size = 0
        file_count = 0
        
        for file_path in self.storage_dir.rglob("*"):
            if file_path.is_file():
                total_size += file_path.stat().st_size
                file_count += 1
        
        return {
            "total_size_bytes": total_size,
            "file_count": file_count,
            "storage_dir": str(self.storage_dir),
        }
