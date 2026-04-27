FROM python:3.11-slim AS builder

WORKDIR /app

# Install build dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy and install dependencies
COPY pyproject.toml setup.py README.md LICENSE /app/
COPY ct_vault /app/ct_vault/

RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir --user .

# Runtime stage
FROM python:3.11-slim

WORKDIR /app

# Create non-root user
RUN useradd -m -u 1000 ctvault

# Install runtime dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy from builder
COPY --from=builder /root/.local /home/ctvault/.local
COPY --chown=ctvault:ctvault . /app/

# Set up environment
ENV PATH=/home/ctvault/.local/bin:$PATH \
    PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1

# Switch to non-root user
USER ctvault

# Create data directory
RUN mkdir -p /home/ctvault/.ctvault && \
    chmod 700 /home/ctvault/.ctvault

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8000/health || exit 1

# Default command
EXPOSE 8000
CMD ["ct-vault", "serve", "--host", "0.0.0.0", "--port", "8000"]
