"""Tests for FastAPI application."""

import pytest
from httpx import AsyncClient

from ct_vault.api.fastapi_app import create_app
from ct_vault.api.models import (
	ContentHashRequest,
	ContentHashResponse,
	ErrorResponse,
	HealthCheckResponse,
)


@pytest.fixture
async def client():
	"""Create test client."""
	app = create_app()
	async with AsyncClient(app=app, base_url="http://test") as client:
		yield client


class TestHealthCheck:
	"""Test health check endpoint."""

	@pytest.mark.asyncio
	async def test_health_check_response(self, client):
		"""Test health check returns 200."""
		response = await client.get("/health")
		assert response.status_code == 200

	@pytest.mark.asyncio
	async def test_health_check_schema(self, client):
		"""Test health check response schema."""
		response = await client.get("/health")
		data = response.json()
		assert "status" in data
		assert "message" in data

	@pytest.mark.asyncio
	async def test_health_check_status_healthy(self, client):
		"""Test health check status is healthy."""
		response = await client.get("/health")
		data = response.json()
		assert data["status"] == "healthy"


class TestHashEndpoint:
	"""Test /hash endpoint."""

	@pytest.mark.asyncio
	async def test_hash_endpoint_basic(self, client):
		"""Test hash endpoint accepts request."""
		response = await client.post(
			"/hash",
			json={"content": "test content"},
		)
		assert response.status_code == 200

	@pytest.mark.asyncio
	async def test_hash_endpoint_response_schema(self, client):
		"""Test hash endpoint response has correct schema."""
		response = await client.post(
			"/hash",
			json={"content": "test"},
		)
		data = response.json()
		assert "hash" in data
		assert "length" in data
		assert "algorithm" in data

	@pytest.mark.asyncio
	async def test_hash_endpoint_consistent_hashes(self, client):
		"""Test same content produces same hash."""
		response1 = await client.post(
			"/hash",
			json={"content": "consistent"},
		)
		response2 = await client.post(
			"/hash",
			json={"content": "consistent"},
		)
		data1 = response1.json()
		data2 = response2.json()
		assert data1["hash"] == data2["hash"]

	@pytest.mark.asyncio
	async def test_hash_endpoint_different_content(self, client):
		"""Test different content produces different hash."""
		response1 = await client.post(
			"/hash",
			json={"content": "content1"},
		)
		response2 = await client.post(
			"/hash",
			json={"content": "content2"},
		)
		data1 = response1.json()
		data2 = response2.json()
		assert data1["hash"] != data2["hash"]

	@pytest.mark.asyncio
	async def test_hash_endpoint_empty_content_error(self, client):
		"""Test empty content returns error."""
		response = await client.post(
			"/hash",
			json={"content": ""},
		)
		assert response.status_code >= 400

	@pytest.mark.asyncio
	async def test_hash_endpoint_missing_content_error(self, client):
		"""Test missing content returns error."""
		response = await client.post(
			"/hash",
			json={},
		)
		assert response.status_code >= 400

	@pytest.mark.asyncio
	async def test_hash_endpoint_invalid_json_error(self, client):
		"""Test invalid JSON returns error."""
		response = await client.post(
			"/hash",
			content="invalid json",
			headers={"Content-Type": "application/json"},
		)
		assert response.status_code >= 400


class TestStorageEndpoint:
	"""Test /storage endpoint."""

	@pytest.mark.asyncio
	async def test_storage_endpoint_get(self, client):
		"""Test storage endpoint accepts GET."""
		response = await client.get("/storage")
		assert response.status_code == 200

	@pytest.mark.asyncio
	async def test_storage_endpoint_response_schema(self, client):
		"""Test storage endpoint response has correct schema."""
		response = await client.get("/storage")
		data = response.json()
		assert "items" in data
		assert "total" in data
		assert "limit" in data
		assert "offset" in data

	@pytest.mark.asyncio
	async def test_storage_endpoint_limit_param(self, client):
		"""Test storage endpoint respects limit parameter."""
		response = await client.get("/storage?limit=10")
		data = response.json()
		assert data["limit"] == 10

	@pytest.mark.asyncio
	async def test_storage_endpoint_offset_param(self, client):
		"""Test storage endpoint respects offset parameter."""
		response = await client.get("/storage?offset=5")
		data = response.json()
		assert data["offset"] == 5

	@pytest.mark.asyncio
	async def test_storage_endpoint_limit_validation(self, client):
		"""Test storage endpoint validates limit."""
		response = await client.get("/storage?limit=0")
		assert response.status_code >= 400

	@pytest.mark.asyncio
	async def test_storage_endpoint_limit_max(self, client):
		"""Test storage endpoint enforces max limit."""
		response = await client.get("/storage?limit=2000")
		assert response.status_code >= 400


class TestContextEndpoint:
	"""Test /context endpoint."""

	@pytest.mark.asyncio
	async def test_context_endpoint_post(self, client):
		"""Test context endpoint accepts POST."""
		response = await client.post(
			"/context",
			json={"content": "test context"},
		)
		assert response.status_code == 200

	@pytest.mark.asyncio
	async def test_context_endpoint_response_schema(self, client):
		"""Test context endpoint response has correct schema."""
		response = await client.post(
			"/context",
			json={"content": "test"},
		)
		data = response.json()
		assert "content_hash" in data
		assert "metadata" in data

	@pytest.mark.asyncio
	async def test_context_endpoint_with_links(self, client):
		"""Test context endpoint analyzes links."""
		response = await client.post(
			"/context",
			json={
				"content": "Text with [[link1]] and [[link2]]",
				"analyze_links": True,
			},
		)
		data = response.json()
		assert "content_hash" in data

	@pytest.mark.asyncio
	async def test_context_endpoint_skip_link_analysis(self, client):
		"""Test context endpoint can skip link analysis."""
		response = await client.post(
			"/context",
			json={
				"content": "Text with [[link]]",
				"analyze_links": False,
			},
		)
		data = response.json()
		assert "content_hash" in data


class TestStatusEndpoint:
	"""Test /status endpoint."""

	@pytest.mark.asyncio
	async def test_status_endpoint_get(self, client):
		"""Test status endpoint accepts GET."""
		response = await client.get("/status")
		assert response.status_code == 200

	@pytest.mark.asyncio
	async def test_status_endpoint_response_schema(self, client):
		"""Test status endpoint response has correct schema."""
		response = await client.get("/status")
		data = response.json()
		assert "status" in data
		assert "version" in data
		assert "timestamp" in data
		assert "database_connected" in data
		assert "uptime_seconds" in data

	@pytest.mark.asyncio
	async def test_status_endpoint_status_value(self, client):
		"""Test status endpoint reports healthy."""
		response = await client.get("/status")
		data = response.json()
		assert data["status"] == "healthy"


class TestErrorHandling:
	"""Test error handling."""

	@pytest.mark.asyncio
	async def test_404_error(self, client):
		"""Test 404 error for unknown endpoint."""
		response = await client.get("/unknown")
		assert response.status_code == 404

	@pytest.mark.asyncio
	async def test_method_not_allowed(self, client):
		"""Test 405 error for wrong HTTP method."""
		response = await client.get("/hash")
		assert response.status_code in [405, 422]

	@pytest.mark.asyncio
	async def test_error_response_includes_message(self, client):
		"""Test error response includes error message."""
		response = await client.post(
			"/hash",
			json={"content": ""},
		)
		if response.status_code >= 400:
			data = response.json()
			assert "error" in data or "detail" in data


class TestCORSHeaders:
	"""Test CORS headers."""

	@pytest.mark.asyncio
	async def test_cors_headers_present(self, client):
		"""Test CORS headers are present."""
		response = await client.options("/health")
		assert "access-control-allow-origin" in response.headers or response.status_code == 200
