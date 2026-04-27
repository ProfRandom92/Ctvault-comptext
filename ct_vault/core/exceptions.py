"""Domain-specific exception classes for CT-Vault."""


class VaultError(Exception):
	"""Base exception for all Vault-related errors."""

	pass


class InvalidHashError(VaultError):
	"""Raised when a hash format is invalid."""

	pass


class DuplicateContentError(VaultError):
	"""Raised when attempting to store duplicate content."""

	pass


class DatabaseError(VaultError):
	"""Raised when a database operation fails."""

	pass


class ConnectionError(VaultError):
	"""Raised when database connection fails."""

	pass


class ParsingError(VaultError):
	"""Raised when parsing of content fails."""

	pass


class InvalidFormatError(VaultError):
	"""Raised when content format is invalid."""

	pass


class ValidationError(VaultError):
	"""Raised when input validation fails."""

	pass


class PathTraversalError(VaultError):
	"""Raised when a path traversal attempt is detected."""

	pass
