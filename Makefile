.PHONY: lint
lint:
	uv run ruff check
	uv run mypy .

.PHONY: fmt
fmt:
	uv run ruff format
	uv run ruff check --fix
