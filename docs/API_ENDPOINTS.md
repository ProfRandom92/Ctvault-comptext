# CT-Vault API Endpoints

## Overview

The CT-Vault FastAPI server provides RESTful endpoints for content management, hashing, and context analysis.

Base URL: `http://localhost:8000`

## Endpoints

### Health Check
**GET** `/health`

Check if the service is running and healthy.

**Response (200 OK):**
```json
{
  "status": "healthy",
  "message": "Service is running"
}
```

---

### Hash Content
**POST** `/hash`

Calculate SHA-256 hash for provided content.

**Request:**
```json
{
  "content": "Your content to hash"
}
```

**Response (200 OK):**
```json
{
  "hash": "185f8db32271fe25f561a6fc938b2e264306ec304eda518007d1764826381969",
  "length": 19,
  "algorithm": "sha256"
}
```

**Errors:**
- `400 Bad Request` - Empty or missing content
- `422 Unprocessable Entity` - Invalid request schema

---

### Query Storage
**GET** `/storage`

Query stored content with pagination and filtering.

**Query Parameters:**
- `hash` (optional, string) - Filter by specific hash
- `content_type` (optional, string) - Filter by content type
- `limit` (optional, integer, default=50, max=1000) - Results per page
- `offset` (optional, integer, default=0) - Pagination offset

**Example:** `GET /storage?limit=10&offset=0`

**Response (200 OK):**
```json
{
  "items": [
    {
      "hash": "abc123...",
      "content_type": "text",
      "size": 1024,
      "created_at": "2026-04-27T10:00:00Z"
    }
  ],
  "total": 150,
  "limit": 10,
  "offset": 0
}
```

**Errors:**
- `400 Bad Request` - Invalid parameters (limit > 1000, negative offset)
- `404 Not Found` - No content found

---

### Analyze Context
**POST** `/context`

Analyze content for links, context, and hierarchy.

**Request:**
```json
{
  "content": "Text with [[links]] and [[nested.structure]]",
  "analyze_links": true,
  "extract_hierarchy": true
}
```

**Response (200 OK):**
```json
{
  "content_hash": "abc123...",
  "link_analysis": {
    "links": [
      {
        "text": "[[links]]",
        "target": "links",
        "line_number": 1
      }
    ],
    "unique_targets": 2,
    "max_depth": 2
  },
  "metadata": {
    "analyzed_at": "2026-04-27T10:00:00Z",
    "source_file": null,
    "link_count": 2
  },
  "summary": "Content with 2 links analyzed successfully"
}
```

**Errors:**
- `400 Bad Request` - Empty or missing content
- `422 Unprocessable Entity` - Invalid request schema

---

### System Status
**GET** `/status`

Get comprehensive system status information.

**Response (200 OK):**
```json
{
  "status": "healthy",
  "version": "0.1.0",
  "timestamp": "2026-04-27T10:00:00Z",
  "database_connected": true,
  "uptime_seconds": 3600
}
```

**Possible Status Values:**
- `healthy` - All systems operational
- `degraded` - Some systems not responsive
- `error` - Critical failure

---

## Error Responses

All error responses follow this format:

```json
{
  "error": "Error type",
  "detail": "Detailed error message",
  "timestamp": "2026-04-27T10:00:00Z",
  "path": "/endpoint"
}
```

### Common HTTP Status Codes

- `200 OK` - Request successful
- `400 Bad Request` - Invalid input parameters
- `404 Not Found` - Resource not found
- `405 Method Not Allowed` - Wrong HTTP method
- `422 Unprocessable Entity` - Invalid request data
- `500 Internal Server Error` - Server error
- `503 Service Unavailable` - Service temporarily unavailable

---

## CORS

The API includes CORS headers to allow requests from authorized origins:

```
Access-Control-Allow-Origin: *
Access-Control-Allow-Methods: GET, POST, OPTIONS
Access-Control-Allow-Headers: Content-Type
```

---

## Authentication

Current version does not require authentication. Future versions may implement:
- API Key authentication
- JWT tokens
- OAuth2 integration

---

## Rate Limiting

Not currently implemented. Future versions will include:
- Request rate limiting per IP
- Per-user quotas
- Backpressure handling

---

## Examples

### cURL

```bash
# Health check
curl http://localhost:8000/health

# Hash content
curl -X POST http://localhost:8000/hash \
  -H "Content-Type: application/json" \
  -d '{"content": "test"}'

# Query storage
curl "http://localhost:8000/storage?limit=5&offset=0"

# Analyze context
curl -X POST http://localhost:8000/context \
  -H "Content-Type: application/json" \
  -d '{"content": "Text with [[links]]", "analyze_links": true}'
```

### Python

```python
import httpx

async with httpx.AsyncClient(base_url="http://localhost:8000") as client:
    # Health check
    response = await client.get("/health")
    
    # Hash content
    response = await client.post("/hash", json={"content": "test"})
    
    # Query storage
    response = await client.get("/storage", params={"limit": 10})
    
    # Analyze context
    response = await client.post("/context", json={
        "content": "Text with [[links]]",
        "analyze_links": True
    })
```

---

## See Also

- [README.md](../README.md) - Project overview
- [DEPLOYMENT.md](DEPLOYMENT.md) - Deployment instructions
- [TESTING.md](TESTING.md) - Testing guide
