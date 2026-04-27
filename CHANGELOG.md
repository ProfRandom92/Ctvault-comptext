# Changelog

All notable changes to CT-Vault will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Initial project setup with complete repository structure
- Content Addressable Storage (CAS) module with SHA-256 hashing
- Database module with SQLite support (5 main tables)
- MemPalace context hierarchy parser (Loci module)
- FastAPI REST API with 5 endpoints (health, hash, storage, context, status)
- CLI with 6 commands (status, list, scan, watch, serve, optimize)
- MCP Server with 4 vault tools
- Comprehensive test suite (50+ tests) targeting 80% coverage
- GitHub Actions CI/CD workflows (tests, lint, security)
- Complete documentation (API, deployment, testing, contributing)
- Pre-commit hooks configuration
- Docker support (Dockerfile, docker-compose)
- Development utilities (Makefile, .env.example)

### Dependencies
- FastAPI for REST API
- SQLAlchemy for database ORM
- Click for CLI framework
- Pytest for testing
- Black, isort, flake8, mypy for code quality

---

## [0.1.0] - 2026-04-27

### Added

#### Core Functionality
- **ContentAddressableStorage (CAS)** - SHA-256 content storage and retrieval
  - File-based storage backend
  - Hash-based deduplication
  - Efficient content lookup

- **Database Module** - SQLite database with 5 tables
  - `content` - Stores content hashes and metadata
  - `links` - Stores document links and references
  - `context` - Stores context analysis results
  - `hierarchy` - Stores MemPalace hierarchy
  - `metadata` - Stores document metadata

- **Loci (MemPalace) Parser** - Context hierarchy extraction
  - Parses hierarchical structures
  - Extracts link relationships
  - Supports nested contexts

- **Watcher** - File system monitoring
  - Monitors markdown files
  - Extracts links from changed files
  - Supports directory watching

#### API Layer
- **FastAPI REST Server** with 5 main endpoints:
  - `GET /health` - Service health check
  - `POST /hash` - Content hashing
  - `GET /storage` - Query stored content
  - `POST /context` - Context analysis
  - `GET /status` - System status

- **Error Handling** - Comprehensive error responses
- **CORS Support** - Cross-origin resource sharing
- **Input Validation** - Pydantic models for all requests

#### CLI Interface
- **6 Main Commands**:
  - `status` - Show vault statistics
  - `list` - List stored content
  - `scan <path>` - Scan directory for content
  - `watch <path>` - Watch directory for changes
  - `serve` - Start API server
  - `optimize` - Optimize database

#### Testing Infrastructure
- **Unit Tests** (50+ tests)
  - CAS module tests (30+ tests)
  - Validation tests (30+ tests)
  - API endpoint tests (20+ tests)
  - CLI command tests (10+ tests)

- **Fixtures** for:
  - Async event loop
  - Temporary databases
  - Sample content
  - Database instances

- **CI/CD Workflows** for:
  - Testing (pytest with coverage)
  - Linting (black, isort, flake8, mypy)
  - Security scanning (bandit, safety)

#### Documentation
- **API Reference** - Complete endpoint documentation with examples
- **Deployment Guide** - Production setup instructions
- **Testing Guide** - Test structure and best practices
- **Contributing Guide** - Developer guidelines and workflow
- **Architecture** - System design documentation
- **Science** - Technical background and algorithms

#### Developer Tools
- **Pre-commit Hooks** - Automated code quality checks
- **Docker Support** - Container image and compose file
- **Makefile** - Common development commands
- **Environment Template** - .env.example configuration

### Technical Details

#### Architecture
- Modular design with clear separation of concerns
- Async-ready with asyncio support
- Type-hinted codebase (Python 3.10+)
- Production-ready error handling

#### Code Quality
- 80%+ test coverage target
- Black code formatting
- isort import sorting
- flake8 linting
- mypy type checking

#### Security
- SQL parameter binding (no injection)
- Path traversal protection
- Input validation for all endpoints
- Graceful handling of missing dependencies

#### Performance
- Efficient hash-based content storage
- Database indexing for common queries
- Async database operations
- Minimal memory footprint

### Known Issues
- Placeholder implementations in CLI commands
- MCP Server tools not fully wired
- No authentication/authorization yet
- No rate limiting
- No caching layer

### Future Roadmap
- Authentication and authorization
- Redis caching layer
- Advanced analytics
- Web UI dashboard
- GraphQL API
- Multi-tenancy support
- Distributed architecture
- Plugin system

---

## Release Notes

### Version 0.1.0 - Initial Release

This is the foundation release establishing the core architecture and basic functionality of CT-Vault.

**Main Features:**
- Content addressable storage
- Context analysis and hierarchy extraction
- RESTful API and CLI interfaces
- Comprehensive testing infrastructure
- Production deployment guidance

**Requirements:**
- Python 3.10+
- SQLite (included)
- ~50MB disk space for dependencies

**Installation:**
```bash
pip install ctvault
```

**Quick Start:**
```bash
ct-vault serve
# Visit http://localhost:8000/health
```

---

[Unreleased]: https://github.com/ProfRandom92/Ctvault-comptext/compare/v0.1.0...main
[0.1.0]: https://github.com/ProfRandom92/Ctvault-comptext/releases/tag/v0.1.0
