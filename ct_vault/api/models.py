"""Pydantic models for API requests and responses."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class LinkInfo(BaseModel):
	"""Information about a link reference."""

	text: str
	target: str
	line_number: Optional[int] = None


class ContextMetadata(BaseModel):
	"""Metadata about a context analysis."""

	analyzed_at: datetime = Field(default_factory=datetime.utcnow)
	source_file: Optional[str] = None
	link_count: int = 0


class ContentHashRequest(BaseModel):
	"""Request to hash content."""

	content: str = Field(..., min_length=1, description="Content to hash")


class ContentHashResponse(BaseModel):
	"""Response with content hash."""

	hash: str
	length: int
	algorithm: str = "sha256"


class StorageQueryRequest(BaseModel):
	"""Request to query storage."""

	hash: Optional[str] = None
	content_type: Optional[str] = None
	limit: int = Field(default=50, ge=1, le=1000)
	offset: int = Field(default=0, ge=0)


class StorageQueryResponse(BaseModel):
	"""Response with storage query results."""

	items: list[dict]
	total: int
	limit: int
	offset: int


class ContextRequest(BaseModel):
	"""Request for context analysis."""

	content: str = Field(..., min_length=1)
	analyze_links: bool = True
	extract_hierarchy: bool = True


class LinkAnalysis(BaseModel):
	"""Analysis of links in content."""

	links: list[LinkInfo]
	unique_targets: int
	max_depth: int


class ContextAnalysisResponse(BaseModel):
	"""Response with context analysis results."""

	content_hash: str
	link_analysis: Optional[LinkAnalysis] = None
	metadata: ContextMetadata
	summary: str


class StatusResponse(BaseModel):
	"""Response with system status."""

	status: str = "healthy"
	version: str
	timestamp: datetime = Field(default_factory=datetime.utcnow)
	database_connected: bool
	uptime_seconds: int


class HealthCheckResponse(BaseModel):
	"""Response for health check endpoint."""

	status: str
	message: str


class ErrorResponse(BaseModel):
	"""Response for error cases."""

	error: str
	detail: Optional[str] = None
	timestamp: datetime = Field(default_factory=datetime.utcnow)
	path: Optional[str] = None
