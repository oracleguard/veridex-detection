.PHONY: install test lint format

install:
	pip install -r requirements.txt

test:
	pytest tests/

lint:
	black src/
	mypy src/

format:
	black src/ tests/
