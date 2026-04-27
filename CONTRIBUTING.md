# Contributing to CT-Vault

Thank you for your interest in contributing to CT-Vault! This document provides guidelines and instructions for developers.

## Code of Conduct

Be respectful and inclusive. Treat all contributors with courtesy and professionalism.

## Getting Started

### Prerequisites

- Python 3.10 or higher
- pip or poetry
- git

### Development Setup

1. **Clone the repository:**
```bash
git clone https://github.com/ProfRandom92/Ctvault-comptext.git
cd Ctvault-comptext
```

2. **Create a virtual environment:**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install -e ".[dev]"
```

4. **Install pre-commit hooks:**
```bash
pre-commit install
```

5. **Run tests to verify setup:**
```bash
pytest tests/
```

## Code Style Guide

### Python Code Style

We follow [PEP 8](https://pep8.org/) with the following tools:

**Black** - Code formatting
```bash
black ct_vault tests
```

**isort** - Import sorting
```bash
isort ct_vault tests
```

**flake8** - Linting
```bash
flake8 ct_vault tests
```

**mypy** - Type checking
```bash
mypy ct_vault
```

### Naming Conventions

- **Functions/variables:** `snake_case`
- **Classes:** `PascalCase`
- **Constants:** `UPPER_SNAKE_CASE`
- **Private members:** prefix with `_`

### Type Hints

Use type hints for all public functions:
```python
def process_content(content: str, max_length: int = 1000) -> dict[str, Any]:
	"""Process and validate content.
	
	Args:
		content: Text to process
		max_length: Maximum allowed length
		
	Returns:
		Processing result dictionary
	"""
	...
```

### Documentation

- Use docstrings for all modules, classes, and public functions
- Use Google-style docstring format
- Keep comments minimal - code should be self-documenting

### Example Function

```python
async def store_content(self, content: str, content_type: str = "text") -> str:
	"""Store content and return its SHA-256 hash.
	
	Args:
		content: Content to store
		content_type: Type of content (default: 'text')
		
	Returns:
		SHA-256 hash of stored content
		
	Raises:
		ValidationError: If content is empty or exceeds size limits
		DatabaseError: If storage operation fails
	"""
	validate_content(content)
	hash_val = self.cas.hash_content(content)
	await self.db.store_content(hash_val, content, content_type)
	return hash_val
```

## Testing Requirements

### Coverage Requirements

- Minimum 80% code coverage
- All public methods must have tests
- Edge cases should be tested
- Error cases must be tested

### Running Tests

```bash
# Run all tests
pytest tests/

# Run with coverage
pytest tests/ --cov=ct_vault --cov-report=html

# Run specific test file
pytest tests/test_cas.py -v

# Run specific test
pytest tests/test_cas.py::TestCASBasics::test_hash_content -v
```

### Test Structure

```python
import pytest
from ct_vault.module import function

class TestFunctionality:
	"""Test function_name functionality."""
	
	def test_happy_path(self):
		"""Test normal operation."""
		result = function("input")
		assert result == "expected"
	
	def test_error_case(self):
		"""Test error handling."""
		with pytest.raises(ValueError):
			function("")
	
	@pytest.mark.asyncio
	async def test_async_operation(self):
		"""Test async function."""
		result = await async_function()
		assert result is not None
```

## Pull Request Process

### Before Submitting

1. **Ensure tests pass:**
```bash
pytest tests/ --cov=ct_vault
```

2. **Format code:**
```bash
black ct_vault tests
isort ct_vault tests
```

3. **Check types:**
```bash
mypy ct_vault
```

4. **Lint code:**
```bash
flake8 ct_vault tests
```

### Submitting a PR

1. **Fork and create a branch:**
```bash
git checkout -b feature/your-feature-name
```

2. **Make your changes** with clear, atomic commits

3. **Push to your fork:**
```bash
git push origin feature/your-feature-name
```

4. **Create Pull Request** with:
   - Clear title describing the change
   - Description of what changed and why
   - Reference to any related issues (#123)
   - Test results showing coverage maintained

### PR Review Process

- At least one approval required
- All CI checks must pass
- Coverage must not decrease
- Code style must follow guidelines

## Issue Reporting

### Reporting Bugs

When reporting a bug, include:
- Clear description of the issue
- Steps to reproduce
- Expected behavior
- Actual behavior
- Python version and OS
- Error traceback or logs

### Feature Requests

For feature requests:
- Describe the desired functionality
- Explain the use case
- Suggest implementation approach if possible
- Link to any related issues or discussions

## Commit Message Guidelines

Use clear, descriptive commit messages:

```
feat: Add new validation function for paths

- Implement validate_file_path() with traversal protection
- Add comprehensive test coverage
- Update documentation

Fixes #123
```

### Commit Types

- `feat:` - New feature
- `fix:` - Bug fix
- `docs:` - Documentation update
- `test:` - Test addition or modification
- `refactor:` - Code refactoring
- `perf:` - Performance improvement
- `chore:` - Build, dependencies, etc.

## Git Workflow

1. **Create feature branch:**
```bash
git checkout -b feature/description
```

2. **Make commits:**
```bash
git commit -m "feat: description"
```

3. **Keep updated with main:**
```bash
git fetch origin
git rebase origin/main
```

4. **Push and create PR:**
```bash
git push origin feature/description
```

## Development Workflow

### Running Locally

```bash
# Start development server
python -m ct_vault.api.fastapi_app

# Or use CLI
ct-vault serve

# Run tests in watch mode (requires pytest-watch)
ptw tests/
```

### Database

For development, SQLite is used by default:
```bash
# Location: ./vault.db (local file)
# Connection string: sqlite:///vault.db
```

To reset database:
```bash
rm vault.db
```

## Documentation

- Update docs/ when adding features
- Keep API_ENDPOINTS.md in sync with changes
- Update CHANGELOG.md for releases
- Link related issues and PRs in documentation

## Performance

- Profile before and after optimizations
- Use pytest-benchmark for timing tests
- Avoid premature optimization
- Document performance-critical sections

## Security

- Never commit secrets (.env, API keys)
- Run bandit for security checks: `bandit -r ct_vault`
- Use parameterized queries (already implemented)
- Validate all user input
- Report security issues privately

## Questions?

- Create a GitHub issue for questions
- Check existing issues and discussions
- Read the documentation first

## Additional Resources

- [README.md](README.md) - Project overview
- [ARCHITECTURE.md](docs/ARCHITECTURE.md) - System design
- [API_ENDPOINTS.md](docs/API_ENDPOINTS.md) - API reference
- [DEPLOYMENT.md](docs/DEPLOYMENT.md) - Deployment guide

---

**Thank you for contributing to CT-Vault!**
