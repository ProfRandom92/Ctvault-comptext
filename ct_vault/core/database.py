"""SQLite database schema and operations for CT-Vault"""

import aiosqlite
import logging
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Any

logger = logging.getLogger(__name__)

SCHEMA = """
-- Files table: maps hashes to metadata
CREATE TABLE IF NOT EXISTS files (
    hash TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    mime_type TEXT,
    size_bytes INTEGER,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Wiki links: [[Name]] references
CREATE TABLE IF NOT EXISTS links (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    source_hash TEXT NOT NULL,
    target_name TEXT NOT NULL,
    link_type TEXT DEFAULT 'wiki',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(source_hash) REFERENCES files(hash)
);

-- MemPalace loci: hierarchical organization
CREATE TABLE IF NOT EXISTS loci (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    hash TEXT NOT NULL,
    palace TEXT NOT NULL,
    wing TEXT NOT NULL,
    room TEXT NOT NULL,
    drawer TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(hash) REFERENCES files(hash),
    UNIQUE(hash, palace, wing, room)
);

-- Reviews & approvals for meta-optimizations
CREATE TABLE IF NOT EXISTS reviews (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    hash TEXT NOT NULL,
    reviewer TEXT,
    status TEXT DEFAULT 'pending',
    comment TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(hash) REFERENCES files(hash)
);

-- Pending optimizations (Huxley-Gödel safety)
CREATE TABLE IF NOT EXISTS meta_optimizations_pending (
    id TEXT PRIMARY KEY,
    hash TEXT NOT NULL,
    optimization_type TEXT NOT NULL,
    parameters JSON,
    proposed_by TEXT DEFAULT 'meta_agent',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(hash) REFERENCES files(hash)
);

-- Create indices for performance
CREATE INDEX IF NOT EXISTS idx_files_created ON files(created_at);
CREATE INDEX IF NOT EXISTS idx_links_source ON links(source_hash);
CREATE INDEX IF NOT EXISTS idx_links_target ON links(target_name);
CREATE INDEX IF NOT EXISTS idx_loci_palace ON loci(palace);
CREATE INDEX IF NOT EXISTS idx_loci_wing ON loci(wing);
CREATE INDEX IF NOT EXISTS idx_loci_room ON loci(room);
"""


class VaultDatabase:
    """SQLite database for CT-Vault operations"""

    def __init__(self, db_path: Path = Path("./vault.db")):
        """
        Initialize database.
        
        Args:
            db_path: Path to SQLite database file
        """
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self.conn: Optional[aiosqlite.Connection] = None

    async def connect(self) -> None:
        """Connect to database and initialize schema"""
        self.conn = await aiosqlite.connect(str(self.db_path))
        self.conn.row_factory = aiosqlite.Row
        logger.info(f"Connected to database: {self.db_path}")

    async def init_schema(self) -> None:
        """Initialize database schema"""
        if not self.conn:
            await self.connect()
        
        await self.conn.executescript(SCHEMA)
        await self.conn.commit()
        logger.info("Database schema initialized")

    async def close(self) -> None:
        """Close database connection"""
        if self.conn:
            await self.conn.close()
            logger.info("Database connection closed")

    # Files operations
    async def insert_file(
        self,
        hash_hex: str,
        name: str,
        mime_type: str = None,
        size_bytes: int = 0,
    ) -> None:
        """Insert file metadata"""
        query = """
            INSERT OR IGNORE INTO files (hash, name, mime_type, size_bytes)
            VALUES (?, ?, ?, ?)
        """
        await self.conn.execute(query, (hash_hex, name, mime_type, size_bytes))
        await self.conn.commit()

    async def get_file(self, hash_hex: str) -> Optional[Dict[str, Any]]:
        """Get file metadata by hash"""
        query = "SELECT * FROM files WHERE hash = ?"
        cursor = await self.conn.execute(query, (hash_hex,))
        row = await cursor.fetchone()
        return dict(row) if row else None

    async def list_files(self, limit: int = 100, offset: int = 0) -> List[Dict]:
        """List all files"""
        query = "SELECT * FROM files ORDER BY created_at DESC LIMIT ? OFFSET ?"
        cursor = await self.conn.execute(query, (limit, offset))
        rows = await cursor.fetchall()
        return [dict(row) for row in rows]

    # Links operations
    async def insert_link(
        self,
        source_hash: str,
        target_name: str,
        link_type: str = "wiki",
    ) -> None:
        """Insert wiki link"""
        query = """
            INSERT INTO links (source_hash, target_name, link_type)
            VALUES (?, ?, ?)
        """
        await self.conn.execute(query, (source_hash, target_name, link_type))
        await self.conn.commit()

    async def get_links(self, source_hash: str = None, target_name: str = None) -> List[Dict]:
        """Get links by source or target"""
        if source_hash:
            query = "SELECT * FROM links WHERE source_hash = ?"
            cursor = await self.conn.execute(query, (source_hash,))
        elif target_name:
            query = "SELECT * FROM links WHERE target_name = ?"
            cursor = await self.conn.execute(query, (target_name,))
        else:
            query = "SELECT * FROM links"
            cursor = await self.conn.execute(query)
        
        rows = await cursor.fetchall()
        return [dict(row) for row in rows]

    # Loci operations
    async def insert_loci(
        self,
        hash_hex: str,
        palace: str,
        wing: str,
        room: str,
        drawer: str = None,
    ) -> None:
        """Insert MemPalace location"""
        query = """
            INSERT OR IGNORE INTO loci (hash, palace, wing, room, drawer)
            VALUES (?, ?, ?, ?, ?)
        """
        await self.conn.execute(query, (hash_hex, palace, wing, room, drawer))
        await self.conn.commit()

    async def query_loci(
        self,
        palace: str,
        wing: str = None,
        room: str = None,
    ) -> List[Dict]:
        """Query MemPalace locations"""
        query = "SELECT * FROM loci WHERE palace = ?"
        params = [palace]
        
        if wing:
            query += " AND wing = ?"
            params.append(wing)
        if room:
            query += " AND room = ?"
            params.append(room)
        
        cursor = await self.conn.execute(query, params)
        rows = await cursor.fetchall()
        return [dict(row) for row in rows]

    # Reviews operations
    async def insert_review(
        self,
        hash_hex: str,
        reviewer: str,
        status: str = "pending",
        comment: str = None,
    ) -> None:
        """Insert review"""
        query = """
            INSERT INTO reviews (hash, reviewer, status, comment)
            VALUES (?, ?, ?, ?)
        """
        await self.conn.execute(query, (hash_hex, reviewer, status, comment))
        await self.conn.commit()

    async def get_reviews(self, hash_hex: str) -> List[Dict]:
        """Get reviews for a file"""
        query = "SELECT * FROM reviews WHERE hash = ? ORDER BY created_at DESC"
        cursor = await self.conn.execute(query, (hash_hex,))
        rows = await cursor.fetchall()
        return [dict(row) for row in rows]

    # Meta-optimizations operations
    async def insert_pending_optimization(
        self,
        opt_id: str,
        hash_hex: str,
        opt_type: str,
        parameters: Dict = None,
    ) -> None:
        """Insert pending optimization"""
        import json
        
        query = """
            INSERT INTO meta_optimizations_pending (id, hash, optimization_type, parameters)
            VALUES (?, ?, ?, ?)
        """
        params_json = json.dumps(parameters) if parameters else None
        await self.conn.execute(query, (opt_id, hash_hex, opt_type, params_json))
        await self.conn.commit()

    async def get_pending_optimizations(self) -> List[Dict]:
        """Get all pending optimizations"""
        query = "SELECT * FROM meta_optimizations_pending ORDER BY created_at ASC"
        cursor = await self.conn.execute(query)
        rows = await cursor.fetchall()
        return [dict(row) for row in rows]

    async def delete_pending_optimization(self, opt_id: str) -> None:
        """Delete pending optimization"""
        query = "DELETE FROM meta_optimizations_pending WHERE id = ?"
        await self.conn.execute(query, (opt_id,))
        await self.conn.commit()
