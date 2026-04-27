"""Tests for input validation functions."""

import pytest

from ct_vault.core.exceptions import PathTraversalError, ValidationError
from ct_vault.utils.validation import (
	validate_content,
	validate_file_path,
	validate_hash,
	validate_link_text,
)


class TestPathValidation:
	"""Test file path validation."""

	def test_valid_path(self):
		"""Test valid path is accepted."""
		result = validate_file_path("test.txt")
		assert "test.txt" in result

	def test_relative_path(self):
		"""Test relative path is accepted."""
		result = validate_file_path("folder/file.txt")
		assert "file.txt" in result

	def test_empty_path_raises_error(self):
		"""Test empty path raises ValidationError."""
		with pytest.raises(ValidationError):
			validate_file_path("")

	def test_whitespace_path_raises_error(self):
		"""Test whitespace-only path raises ValidationError."""
		with pytest.raises(ValidationError):
			validate_file_path("   ")

	def test_none_path_raises_error(self):
		"""Test None path raises ValidationError."""
		with pytest.raises(ValidationError):
			validate_file_path(None)

	def test_path_traversal_double_dot_raises_error(self):
		"""Test path traversal with .. raises PathTraversalError."""
		with pytest.raises(PathTraversalError):
			validate_file_path("../../../etc/passwd")

	def test_path_traversal_absolute_raises_error(self):
		"""Test absolute path raises PathTraversalError."""
		with pytest.raises(PathTraversalError):
			validate_file_path("/etc/passwd")

	def test_path_traversal_current_dir_raises_error(self):
		"""Test current directory traversal raises PathTraversalError."""
		with pytest.raises(PathTraversalError):
			validate_file_path("./../../test")

	def test_non_string_path_raises_error(self):
		"""Test non-string path raises ValidationError."""
		with pytest.raises(ValidationError):
			validate_file_path(123)

	def test_path_with_spaces(self):
		"""Test path with spaces is valid."""
		result = validate_file_path("my folder/my file.txt")
		assert "my file.txt" in result

	def test_path_normalization(self):
		"""Test path is normalized."""
		result = validate_file_path("./test/./file.txt")
		assert isinstance(result, str)


class TestHashValidation:
	"""Test SHA-256 hash validation."""

	def test_valid_hash_lowercase(self):
		"""Test valid lowercase hash is accepted."""
		valid_hash = "a" * 64
		result = validate_hash(valid_hash)
		assert result == valid_hash

	def test_valid_hash_with_numbers(self):
		"""Test valid hash with numbers is accepted."""
		valid_hash = "a1b2c3d4" + "e5f6" * 14
		result = validate_hash(valid_hash)
		assert result == valid_hash

	def test_valid_hash_uppercase_normalized(self):
		"""Test uppercase hash is normalized to lowercase."""
		uppercase_hash = "A" * 64
		result = validate_hash(uppercase_hash)
		assert result == "a" * 64

	def test_valid_hash_mixed_case_normalized(self):
		"""Test mixed case hash is normalized."""
		mixed_hash = "AaBbCcDd" * 8
		result = validate_hash(mixed_hash)
		assert result == result.lower()

	def test_hash_too_short_raises_error(self):
		"""Test hash shorter than 64 chars raises ValidationError."""
		with pytest.raises(ValidationError):
			validate_hash("a" * 63)

	def test_hash_too_long_raises_error(self):
		"""Test hash longer than 64 chars raises ValidationError."""
		with pytest.raises(ValidationError):
			validate_hash("a" * 65)

	def test_hash_invalid_characters_raises_error(self):
		"""Test hash with non-hex chars raises ValidationError."""
		invalid_hash = "z" * 64
		with pytest.raises(ValidationError):
			validate_hash(invalid_hash)

	def test_hash_with_special_chars_raises_error(self):
		"""Test hash with special characters raises ValidationError."""
		with pytest.raises(ValidationError):
			validate_hash("a" * 60 + "-!@#")

	def test_empty_hash_raises_error(self):
		"""Test empty hash raises ValidationError."""
		with pytest.raises(ValidationError):
			validate_hash("")

	def test_none_hash_raises_error(self):
		"""Test None hash raises ValidationError."""
		with pytest.raises(ValidationError):
			validate_hash(None)

	def test_whitespace_hash_raises_error(self):
		"""Test whitespace-only hash raises ValidationError."""
		with pytest.raises(ValidationError):
			validate_hash("   ")

	def test_non_string_hash_raises_error(self):
		"""Test non-string hash raises ValidationError."""
		with pytest.raises(ValidationError):
			validate_hash(12345)


class TestContentValidation:
	"""Test content validation."""

	def test_valid_content(self):
		"""Test valid content is accepted."""
		content = "This is valid content"
		result = validate_content(content)
		assert result == content

	def test_multiline_content(self):
		"""Test multiline content is accepted."""
		content = "Line 1\nLine 2\nLine 3"
		result = validate_content(content)
		assert result == content

	def test_unicode_content(self):
		"""Test unicode content is accepted."""
		content = "Hello 世界 🌍"
		result = validate_content(content)
		assert result == content

	def test_empty_content_raises_error(self):
		"""Test empty content raises ValidationError."""
		with pytest.raises(ValidationError):
			validate_content("")

	def test_whitespace_only_raises_error(self):
		"""Test whitespace-only content raises ValidationError."""
		with pytest.raises(ValidationError):
			validate_content("   \n\t  ")

	def test_none_content_raises_error(self):
		"""Test None content raises ValidationError."""
		with pytest.raises(ValidationError):
			validate_content(None)

	def test_non_string_content_raises_error(self):
		"""Test non-string content raises ValidationError."""
		with pytest.raises(ValidationError):
			validate_content(12345)

	def test_content_too_large_raises_error(self):
		"""Test content exceeding 1MB raises ValidationError."""
		large_content = "A" * (1_000_001)
		with pytest.raises(ValidationError):
			validate_content(large_content)

	def test_content_at_size_limit(self):
		"""Test content exactly at 1MB limit is accepted."""
		limit_content = "A" * 1_000_000
		result = validate_content(limit_content)
		assert len(result) == 1_000_000

	def test_special_characters_content(self):
		"""Test content with special characters is accepted."""
		content = "!@#$%^&*()_+-=[]{}|;':\",./<>?"
		result = validate_content(content)
		assert result == content


class TestLinkValidation:
	"""Test link text validation."""

	def test_valid_link(self):
		"""Test valid link format is accepted."""
		link = "[[test]]"
		result = validate_link_text(link)
		assert result == link

	def test_valid_link_with_spaces(self):
		"""Test link with spaces is valid."""
		link = "[[test link]]"
		result = validate_link_text(link)
		assert result == link

	def test_valid_link_with_special_chars(self):
		"""Test link with special characters is valid."""
		link = "[[test-link_123]]"
		result = validate_link_text(link)
		assert result == link

	def test_invalid_link_no_brackets_raises_error(self):
		"""Test link without brackets raises ValidationError."""
		with pytest.raises(ValidationError):
			validate_link_text("test")

	def test_invalid_link_single_brackets_raises_error(self):
		"""Test link with single brackets raises ValidationError."""
		with pytest.raises(ValidationError):
			validate_link_text("[test]")

	def test_invalid_link_empty_raises_error(self):
		"""Test empty link [[]] raises ValidationError."""
		with pytest.raises(ValidationError):
			validate_link_text("[[]]")

	def test_invalid_link_whitespace_only_raises_error(self):
		"""Test whitespace-only link raises ValidationError."""
		with pytest.raises(ValidationError):
			validate_link_text("[[   ]]")

	def test_none_link_raises_error(self):
		"""Test None link raises ValidationError."""
		with pytest.raises(ValidationError):
			validate_link_text(None)

	def test_empty_string_link_raises_error(self):
		"""Test empty string link raises ValidationError."""
		with pytest.raises(ValidationError):
			validate_link_text("")

	def test_non_string_link_raises_error(self):
		"""Test non-string link raises ValidationError."""
		with pytest.raises(ValidationError):
			validate_link_text(123)
