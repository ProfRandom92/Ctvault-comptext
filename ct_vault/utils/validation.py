"""Input validation functions for CT-Vault."""

import os
import re
from pathlib import Path

from ct_vault.core.exceptions import PathTraversalError, ValidationError


def validate_file_path(path: str) -> str:
	"""Validate file path for traversal attacks.

	Raises:
		ValidationError: If path is empty or invalid.
		PathTraversalError: If path attempts traversal.
	"""
	if not path or not isinstance(path, str):
		raise ValidationError("Path must be a non-empty string")

	path = path.strip()

	if ".." in path or path.startswith("/"):
		raise PathTraversalError(f"Invalid path: {path}")

	try:
		resolved = Path(path).resolve()
		return str(resolved)
	except Exception as e:
		raise ValidationError(f"Invalid path: {e}")


def validate_hash(hash_str: str) -> str:
	"""Validate SHA-256 hash format.

	Raises:
		ValidationError: If hash format is invalid.
	"""
	if not hash_str or not isinstance(hash_str, str):
		raise ValidationError("Hash must be a non-empty string")

	if len(hash_str) != 64:
		raise ValidationError("SHA-256 hash must be 64 characters")

	if not re.match(r"^[a-f0-9]{64}$", hash_str.lower()):
		raise ValidationError("Invalid hash format (not valid hexadecimal)")

	return hash_str.lower()


def validate_content(content: str) -> str:
	"""Validate and sanitize text content.

	Raises:
		ValidationError: If content is invalid.
	"""
	if not isinstance(content, str):
		raise ValidationError("Content must be a string")

	if not content.strip():
		raise ValidationError("Content cannot be empty or whitespace only")

	if len(content) > 1_000_000:
		raise ValidationError("Content exceeds maximum size (1MB)")

	return content


def validate_link_text(text: str) -> str:
	"""Validate link text format.

	Raises:
		ValidationError: If link format is invalid.
	"""
	if not text or not isinstance(text, str):
		raise ValidationError("Link text must be a non-empty string")

	if not re.match(r"^\[\[.+\]\]$", text):
		raise ValidationError("Link must be in [[...]] format")

	link_content = text[2:-2].strip()
	if not link_content:
		raise ValidationError("Link content cannot be empty")

	return text
