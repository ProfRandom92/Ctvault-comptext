"""Pytest fixtures and configuration for CT-Vault tests."""

import asyncio
import sqlite3
import tempfile
from pathlib import Path
from typing import AsyncGenerator, Generator

import pytest
import pytest_asyncio

from ct_vault.core.cas import ContentAddressableStorage
from ct_vault.core.database import Database


@pytest.fixture(scope="session")
def event_loop() -> Generator:
	"""Create event loop for async tests."""
	loop = asyncio.new_event_loop()
	asyncio.set_event_loop(loop)
	yield loop
	loop.close()


@pytest.fixture
def temp_db() -> Generator[Path, None, None]:
	"""Create a temporary SQLite database."""
	with tempfile.NamedTemporaryFile(suffix=".db", delete=False) as f:
		db_path = Path(f.name)

	yield db_path

	if db_path.exists():
		db_path.unlink()


@pytest_asyncio.fixture
async def database(temp_db: Path) -> AsyncGenerator[Database, None]:
	"""Create and initialize a test database."""
	db = Database(f"sqlite:///{temp_db}")
	await db.init()
	yield db
	await db.close()


@pytest.fixture
def cas() -> ContentAddressableStorage:
	"""Create a CAS instance with temporary directory."""
	with tempfile.TemporaryDirectory() as tmpdir:
		yield ContentAddressableStorage(Path(tmpdir))


@pytest.fixture
def sample_content() -> dict:
	"""Provide sample content for tests."""
	return {
		"simple": "Hello, World!",
		"markdown": "# Title\n\nSome text with [[links]].",
		"long": "A" * 10000,
		"empty": "",
		"whitespace": "   \n\t  ",
		"unicode": "Hello 世界 🌍",
		"code": "```python\nprint('test')\n```",
	}


@pytest.fixture
def sample_hashes() -> dict:
	"""Provide sample SHA-256 hashes for tests."""
	return {
		"hello": "185f8db32271fe25f561a6fc938b2e264306ec304eda518007d1764826381969",
		"world": "486ea46224d1bb4fb680f34f7c9ad96a8f24ec88be73ea8e5a6c65260e9cb8a7",
		"empty": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
	}


@pytest_asyncio.fixture
async def db_with_content(database: Database, sample_content: dict) -> AsyncGenerator[Database, None]:
	"""Create database with sample content already stored."""
	for key, content in sample_content.items():
		if content.strip():
			try:
				await database.store_content(key, content, "text")
			except Exception:
				pass
	yield database
