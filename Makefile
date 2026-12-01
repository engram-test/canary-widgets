.PHONY: test lint

# Runs the test suite with the sample widgets in tests/cases as fixtures.
test:
	python -m pytest tests/

lint:
	python -m ruff check widgets tests
