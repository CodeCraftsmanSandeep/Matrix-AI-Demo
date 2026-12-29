PYTHON ?= python3
VENV ?= .venv
BIN := $(VENV)/bin

.PHONY: setup test lint run cli sample clean

setup:
	$(PYTHON) -m venv $(VENV)
	$(BIN)/pip install --upgrade pip
	$(BIN)/pip install -e ".[dev]"

test:
	$(BIN)/pytest -q

lint:
	$(BIN)/ruff check src tests app.py

run:
	$(BIN)/streamlit run app.py

cli:
	$(BIN)/matrix-ai "Compare revenue, margins, funding, and unique metrics."

sample: cli

clean:
	rm -rf $(VENV) .pytest_cache .ruff_cache dist build *.egg-info
