.PHONY: help venv install run dev test lint format clean

PYTHON := python
PIP := pip

help:
	@echo "Targets:"
	@echo "  make venv      - create venv (optional)"
	@echo "  make install   - install dependencies"
	@echo "  make run       - run server (no reload)"
	@echo "  make dev       - run server with reload"
	@echo "  make clean     - remove cache files"

venv:
	$(PYTHON) -m venv .venv

install:
	$(PIP) install -r requirements.txt

run:
	uvicorn app.main:app --host 127.0.0.1 --port 8000

dev:
	uvicorn app.main:app --reload --host 127.0.0.1 --port 8000

clean:
	@echo "Cleaning..."
	@for d in .pytest_cache .mypy_cache .ruff_cache __pycache__; do \
		if exist $$d rmdir /s /q $$d; \
	done