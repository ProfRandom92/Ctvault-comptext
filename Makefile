.PHONY: help install dev lint fmt test coverage clean serve docker-build docker-run docker-up docker-down docs

help:
	@echo "CT-Vault Development Commands"
	@echo "============================="
	@echo "make install       - Install dependencies"
	@echo "make dev           - Install dev dependencies"
	@echo "make lint          - Run all linters"
	@echo "make fmt           - Format code with black/isort"
	@echo "make test          - Run tests"
	@echo "make coverage      - Run tests with coverage report"
	@echo "make clean         - Remove build artifacts"
	@echo "make serve         - Start development server"
	@echo "make docker-build  - Build Docker image"
	@echo "make docker-run    - Run Docker container"
	@echo "make docker-up     - Start services with docker-compose"
	@echo "make docker-down   - Stop docker-compose services"
	@echo "make docs          - Build documentation"

install:
	pip install --upgrade pip
	pip install .

dev: install
	pip install -e ".[dev]"
	pre-commit install

lint:
	black --check ct_vault tests
	isort --check-only ct_vault tests
	flake8 ct_vault tests
	mypy ct_vault

fmt:
	black ct_vault tests
	isort ct_vault tests

test:
	pytest tests/ -v

coverage:
	pytest tests/ --cov=ct_vault --cov-report=html --cov-report=term
	@echo "Coverage report: htmlcov/index.html"

clean:
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	rm -rf .pytest_cache .coverage htmlcov dist build *.egg-info
	rm -f vault.db vault.db-journal
	rm -rf vault_storage

serve:
	ct-vault serve --host 0.0.0.0 --port 8000

docker-build:
	docker build -t ctvault:latest .

docker-run:
	docker run -p 8000:8000 \
		-v ctvault-data:/home/ctvault/.ctvault \
		--name ctvault \
		ctvault:latest

docker-up:
	docker-compose up -d

docker-down:
	docker-compose down

docs:
	@echo "Documentation is in docs/ folder"
	@echo "Main files:"
	@echo "  - README.md"
	@echo "  - docs/API_ENDPOINTS.md"
	@echo "  - docs/DEPLOYMENT.md"
	@echo "  - docs/TESTING.md"
	@echo "  - CONTRIBUTING.md"

all: clean install lint test coverage
