# Dockerfile
# syntax=docker/dockerfile:1

# ── Base stage (shared) ─────────────────────────────────────────────────────
FROM python:3.12-slim AS base

# System dependencies for psycopg2, WeasyPrint, Pillow
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    libpq-dev \
    libcairo2 \
    libpango-1.0-0 \
    libpangocairo-1.0-0 \
    libgdk-pixbuf2.0-0 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Install Python dependencies first (cached layer)
COPY pyproject.toml ./
RUN pip install --upgrade pip && pip install -e ".[dev]"

# ── Development stage ────────────────────────────────────────────────────────
FROM base AS development

# Development-only tools
RUN pip install django-debug-toolbar

COPY . .

EXPOSE 8000

# ── Production stage ─────────────────────────────────────────────────────────
FROM base AS production

# No debug tools in production
COPY . .

# Create non-root user for security
RUN useradd --create-home --shell /bin/bash appuser
USER appuser

EXPOSE 8000
CMD ["gunicorn", "config.wsgi:application", "--bind", "0.0.0.0:8000", "--workers", "4"]
