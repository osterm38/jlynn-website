# CLAUDE.md

## Project Overview
A Flask-based website for a private practicing therapist. The site is an
endless-scrolling single-page application that lets the therapist advertise
classes, publish helpful resources, allow clients to schedule appointments,
and showcase past work and presentations.

The core package is `jlynn_website`. The web module (`jlynn_website.web`)
serves the Flask app including the REST API and the single-page UI.

## Modules
| Module | Description |
|---|---|
| `jlynn_website.web` | Flask app with `GET /` (UI) and REST API routes |
| `jlynn_website.scheduling` | Client appointment scheduling logic |
| `jlynn_website.content` | Classes, resources, and presentations data layer |

## Running the Web Server
```bash
# Development server (default: http://127.0.0.1:5000)
uv run jlynn-web

# Custom host/port via environment variables
HOST=0.0.0.0 PORT=8080 uv run jlynn-web
```

## Setup
```bash
uv sync
```

## Common Tasks
```bash
make test       # Run all tests
make lint       # Run ruff + ty
make fmt        # Auto-format code
make check      # lint + test together
```

## Project Conventions
- Source lives under `src/jlynn_website/`
- Tests mirror the source structure: `tests/test_<module>.py`
- All public functions must have type annotations
- Use `pyproject.toml` for all tool configuration — no separate config files

## Coding Rules for Agents
- Never use `print()` for logging — use the `logging` module
- Do not catch bare `Exception` — be specific
- Do not modify `tests/` unless explicitly asked
- Run `make lint` after any edit to source files
- Run `make test` before declaring a task complete
- Keep functions small and focused; prefer composition over inheritance

## What's Off-Limits
- Do not commit `.env` files or secrets
- Do not install packages globally — always update `pyproject.toml`
- Do not delete or overwrite `pyproject.toml` wholesale
