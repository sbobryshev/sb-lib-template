#!/bin/sh
set -e

print_step() {
    echo "========================================"
    echo "==> $1"
}

print_step "Running ruff check..."
uv run ruff check --fix

print_step "Running ruff format..."
uv run ruff format

print_step "Running mypy..."
uv run mypy .

print_step "Checking package dependencies..."
uv pip check

print_step "Running pytest..."
uv run pytest ./tests

print_step "All tests passed!"
