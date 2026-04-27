# CT-Vault Testing Guide

## Overview

CT-Vault uses pytest for unit and integration testing with a target of 80%+ code coverage.

## Test Structure

```
tests/
├── conftest.py          # Pytest fixtures and configuration
├── test_cas.py          # Content Addressable Storage tests
├── test_validation.py   # Input validation tests
├── test_api.py          # FastAPI endpoint tests
├── test_cli.py          # CLI command tests
└── __init__.py
```

## Running Tests

### All Tests

```bash
pytest tests/
```

### With Coverage Report

```bash
pytest tests/ --cov=ct_vault --cov-report=html --cov-report=term
```

### Specific Test File

```bash
pytest tests/test_cas.py -v
```

### Specific Test Class

```bash
pytest tests/test_cas.py::TestCASBasics -v
```

### Specific Test Function

```bash
pytest tests/test_cas.py::TestCASBasics::test_hash_content -v
```

### Run with Markers

```bash
# Run only async tests
pytest tests/ -m asyncio

# Run all except slow tests
pytest tests/ -m "not slow"
```

### Parallel Execution

```bash
pip install pytest-xdist
pytest tests/ -n auto
```

### Watch Mode

```bash
pip install pytest-watch
ptw tests/
```

## Test Categories

### Unit Tests

Test individual functions in isolation:
- `test_cas.py` - Hash and storage functions
- `test_validation.py` - Input validation
- `test_cli.py` - Command parsing

### Integration Tests

Test components working together:
- `test_api.py` - Full API endpoint workflows
- Database with API integration
- CLI with database operations

### Async Tests

Tests for async/await code:
```python
@pytest.mark.asyncio
async def test_async_operation():
    result = await async_function()
    assert result is not None
```

## Fixtures

Common fixtures defined in `conftest.py`:

### `event_loop`
Provides async event loop for async tests.

```python
@pytest.mark.asyncio
async def test_with_loop(event_loop):
    # Use event loop
    result = await async_operation()
```

### `temp_db`
Creates temporary SQLite database.

```python
@pytest.fixture
def temp_db(tmp_path):
    db_path = tmp_path / "test.db"
    yield db_path
```

### `database`
Initialized and ready database instance.

```python
@pytest.mark.asyncio
async def test_database_operation(database):
    hash_val = await database.store_content("test", "content", "text")
    assert hash_val is not None
```

### `cas`
CAS instance with temporary storage.

```python
def test_cas_storage(cas):
    hash_val = cas.store_content("test")
    retrieved = cas.retrieve_content(hash_val)
    assert retrieved == "test"
```

### `sample_content`
Dictionary of sample content for testing.

```python
def test_with_samples(sample_content):
    content = sample_content["markdown"]
    assert "[[links]]" in content
```

## Coverage Requirements

- **Minimum:** 80% overall coverage
- **Core modules:** 90%+ coverage required
- **API layer:** 85%+ coverage required

### View Coverage Report

```bash
pytest tests/ --cov=ct_vault --cov-report=html
open htmlcov/index.html
```

## Writing Tests

### Test Naming Convention

```python
class Test[ComponentName]:
    """Test [component] functionality."""
    
    def test_[feature]_[scenario](self):
        """Test [specific behavior]."""
```

### Simple Test

```python
def test_hash_consistency(cas):
    """Test hash is consistent for same content."""
    content = "test"
    hash1 = cas.hash_content(content)
    hash2 = cas.hash_content(content)
    assert hash1 == hash2
```

### Test with Fixtures

```python
def test_store_and_retrieve(cas):
    """Test storing and retrieving content."""
    original = "test content"
    hash_val = cas.store_content(original)
    retrieved = cas.retrieve_content(hash_val)
    assert retrieved == original
```

### Test Error Handling

```python
def test_empty_content_raises_error(cas):
    """Test empty content raises ValidationError."""
    with pytest.raises(ValidationError):
        validate_content("")
```

### Async Test

```python
@pytest.mark.asyncio
async def test_async_database_operation(database):
    """Test async database operation."""
    result = await database.store_content("hash", "content", "text")
    assert result is not None
```

### Parametrized Test

```python
@pytest.mark.parametrize("content,expected", [
    ("test", 4),
    ("longer", 6),
    ("", 0),
])
def test_content_length(content, expected):
    """Test content length calculation."""
    assert len(content) == expected
```

## Mocking

### Mock External Dependencies

```python
from unittest.mock import Mock, patch, AsyncMock

def test_with_mock():
    """Test with mocked dependency."""
    mock_db = Mock()
    mock_db.query.return_value = []
    
    # Use mock_db in test
    result = function_using_db(mock_db)
    assert mock_db.query.called
```

### Mock Async Functions

```python
@pytest.mark.asyncio
async def test_async_with_mock():
    """Test async with mocked dependency."""
    mock_db = AsyncMock()
    mock_db.store.return_value = "hash123"
    
    result = await function_using_async_db(mock_db)
    assert result == "hash123"
```

## CI/CD Integration

Tests run automatically on:
- Push to main/develop branches
- Pull requests
- Scheduled daily security scans

See `.github/workflows/tests.yml` for configuration.

## Performance Testing

### Benchmark Tests

```bash
pip install pytest-benchmark

pytest tests/ --benchmark-only
```

### Example Benchmark Test

```python
def test_hash_performance(benchmark, cas):
    """Benchmark hash computation."""
    content = "test" * 1000
    result = benchmark(cas.hash_content, content)
    assert len(result) == 64
```

## Debugging Tests

### Print Debug Information

```python
def test_with_debug():
    result = function()
    print(f"Result: {result}")  # Visible with -s flag
    assert result is not None
```

View with: `pytest tests/ -s`

### Use pdb

```python
def test_with_breakpoint():
    result = function()
    breakpoint()  # Execution pauses here
    assert result is not None
```

Run with: `pytest tests/ --pdb`

### Use pytest.fail

```python
def test_with_message():
    result = function()
    if result is None:
        pytest.fail("Result should not be None")
```

## Test Best Practices

1. **Arrange-Act-Assert Pattern:**
   ```python
   def test_example():
       # Arrange - setup
       content = "test"
       
       # Act - execute
       hash_val = cas.hash_content(content)
       
       # Assert - verify
       assert len(hash_val) == 64
   ```

2. **One assertion per concept** (multiple assertions okay)

3. **Use meaningful names** that describe what's being tested

4. **Test edge cases:**
   - Empty inputs
   - Boundary values
   - Special characters
   - Unicode
   - Null/None values

5. **Isolate tests** - no dependencies between tests

6. **Use fixtures** for setup/teardown

7. **Mock external services** (API calls, databases, etc.)

## Common Issues

### Async Test Fails with "no running event loop"

Solution: Use `@pytest.mark.asyncio` decorator

```python
@pytest.mark.asyncio
async def test_async():
    ...
```

### Database Locked Error

Solution: Use in-memory SQLite for tests

```python
DATABASE_URL = "sqlite:///:memory:"
```

### Test Interdependency

Solution: Use fixtures with fresh instances

```python
@pytest.fixture
def database():
    db = Database(":memory:")
    db.init()
    yield db
    db.close()
```

### Slow Tests

Solution: Mark as slow and skip

```python
@pytest.mark.slow
def test_slow_operation():
    ...

# Run without slow tests:
# pytest tests/ -m "not slow"
```

## Continuous Integration

Tests are automatically run by GitHub Actions:

- **On push** - to main and develop branches
- **On PR** - to main and develop branches  
- **Daily** - security scans at midnight UTC

View results: https://github.com/ProfRandom92/Ctvault-comptext/actions

## Resources

- [Pytest Documentation](https://docs.pytest.org/)
- [Pytest Async Support](https://docs.pytest.org/en/latest/asyncio.html)
- [Pytest Fixtures](https://docs.pytest.org/en/latest/how-to_fixtures.html)
- [Python unittest.mock](https://docs.python.org/3/library/unittest.mock.html)

---

Last Updated: 2026-04-27
