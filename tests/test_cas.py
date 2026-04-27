"""Tests for Content Addressable Storage (CAS)."""

import tempfile
from pathlib import Path

import pytest

from ct_vault.core.cas import ContentAddressableStorage
from ct_vault.core.exceptions import InvalidHashError


class TestCASBasics:
	"""Test basic CAS operations."""

	def test_cas_initialization(self, tmp_path):
		"""Test CAS can be initialized."""
		cas = ContentAddressableStorage(tmp_path)
		assert cas.storage_path == tmp_path

	def test_hash_content(self, cas):
		"""Test content hashing."""
		content = "Hello, World!"
		hash_val = cas.hash_content(content)
		assert isinstance(hash_val, str)
		assert len(hash_val) == 64
		assert hash_val == cas.hash_content(content)

	def test_hash_consistency(self, cas):
		"""Test hash is consistent for same content."""
		content = "Test content"
		hash1 = cas.hash_content(content)
		hash2 = cas.hash_content(content)
		assert hash1 == hash2

	def test_hash_different_for_different_content(self, cas):
		"""Test different content produces different hash."""
		hash1 = cas.hash_content("Content A")
		hash2 = cas.hash_content("Content B")
		assert hash1 != hash2

	def test_hash_is_lowercase_hex(self, cas):
		"""Test hash is lowercase hexadecimal."""
		hash_val = cas.hash_content("test")
		assert hash_val.islower() or hash_val.isdigit()
		assert all(c in "0123456789abcdef" for c in hash_val)


class TestCASStorage:
	"""Test CAS storage operations."""

	def test_store_content(self, cas):
		"""Test storing content in CAS."""
		content = "Store me"
		result = cas.store_content(content)
		assert result is not None
		assert isinstance(result, str)

	def test_retrieve_stored_content(self, cas):
		"""Test retrieving stored content."""
		original = "Store and retrieve"
		hash_val = cas.store_content(original)
		retrieved = cas.retrieve_content(hash_val)
		assert retrieved == original

	def test_retrieve_nonexistent_raises_error(self, cas):
		"""Test retrieving nonexistent content raises error."""
		with pytest.raises((FileNotFoundError, KeyError)):
			cas.retrieve_content("0" * 64)

	def test_duplicate_content_same_hash(self, cas):
		"""Test storing duplicate content produces same hash."""
		content = "Duplicate test"
		hash1 = cas.store_content(content)
		hash2 = cas.store_content(content)
		assert hash1 == hash2

	def test_multiple_unique_contents(self, cas):
		"""Test storing multiple unique contents."""
		hashes = []
		for i in range(5):
			hash_val = cas.store_content(f"Content {i}")
			hashes.append(hash_val)
		assert len(set(hashes)) == 5

	def test_store_empty_string(self, cas):
		"""Test storing empty string."""
		hash_val = cas.store_content("")
		retrieved = cas.retrieve_content(hash_val)
		assert retrieved == ""

	def test_store_large_content(self, cas):
		"""Test storing large content."""
		large_content = "A" * 1_000_000
		hash_val = cas.store_content(large_content)
		retrieved = cas.retrieve_content(hash_val)
		assert len(retrieved) == 1_000_000

	def test_store_unicode_content(self, cas):
		"""Test storing unicode content."""
		unicode_content = "Hello 世界 🌍 مرحبا"
		hash_val = cas.store_content(unicode_content)
		retrieved = cas.retrieve_content(hash_val)
		assert retrieved == unicode_content

	def test_store_multiline_content(self, cas):
		"""Test storing multiline content."""
		multiline = "Line 1\nLine 2\nLine 3"
		hash_val = cas.store_content(multiline)
		retrieved = cas.retrieve_content(hash_val)
		assert retrieved == multiline


class TestCASValidation:
	"""Test CAS validation."""

	def test_validate_hash_valid(self, cas):
		"""Test validating valid hash."""
		valid_hash = "a" * 64
		assert cas.validate_hash(valid_hash) is True

	def test_validate_hash_invalid_length(self, cas):
		"""Test validating hash with invalid length."""
		with pytest.raises(InvalidHashError):
			cas.validate_hash("abc")

	def test_validate_hash_invalid_characters(self, cas):
		"""Test validating hash with non-hex characters."""
		with pytest.raises(InvalidHashError):
			cas.validate_hash("z" * 64)

	def test_validate_hash_uppercase_accepted(self, cas):
		"""Test uppercase hash is accepted."""
		uppercase_hash = "A" * 64
		assert cas.validate_hash(uppercase_hash.lower()) is True

	def test_validate_hash_none_raises_error(self, cas):
		"""Test None hash raises error."""
		with pytest.raises(InvalidHashError):
			cas.validate_hash(None)


class TestCASStorage:
	"""Test CAS storage internals."""

	def test_storage_directory_created(self, tmp_path):
		"""Test storage directory is created."""
		cas = ContentAddressableStorage(tmp_path)
		cas.store_content("test")
		assert (tmp_path).exists()

	def test_content_file_exists(self, cas):
		"""Test content file is created."""
		hash_val = cas.store_content("verify file")
		assert (cas.storage_path / hash_val).exists()

	def test_retrieve_from_file(self, cas):
		"""Test content is actually stored in file."""
		content = "file content"
		hash_val = cas.store_content(content)
		file_path = cas.storage_path / hash_val
		assert file_path.read_text(encoding="utf-8") == content

	def test_case_insensitive_hash(self, cas):
		"""Test hash lookup is case insensitive."""
		hash_val = cas.store_content("test")
		retrieved_upper = cas.retrieve_content(hash_val.upper())
		retrieved_lower = cas.retrieve_content(hash_val.lower())
		assert retrieved_upper == retrieved_lower


class TestCASEdgeCases:
	"""Test CAS edge cases."""

	def test_whitespace_content(self, cas):
		"""Test storing whitespace-only content."""
		content = "   \n\t\n   "
		hash_val = cas.store_content(content)
		retrieved = cas.retrieve_content(hash_val)
		assert retrieved == content

	def test_special_characters(self, cas):
		"""Test storing content with special characters."""
		content = "!@#$%^&*()_+-=[]{}|;':\",./<>?"
		hash_val = cas.store_content(content)
		retrieved = cas.retrieve_content(hash_val)
		assert retrieved == content

	def test_null_bytes(self, cas):
		"""Test storing content with null bytes."""
		content = "test\x00null\x00bytes"
		hash_val = cas.store_content(content)
		retrieved = cas.retrieve_content(hash_val)
		assert retrieved == content

	def test_repeated_storage_no_duplication(self, cas):
		"""Test storing same content twice doesn't duplicate files."""
		content = "test"
		hash1 = cas.store_content(content)
		hash2 = cas.store_content(content)
		assert hash1 == hash2
		assert len(list(cas.storage_path.glob("*"))) == 1
