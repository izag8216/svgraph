# Contributing to svgraph

Thank you for your interest in contributing!

## Development Setup

```bash
git clone https://github.com/izag8216/svgraph.git
cd svgraph
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
```

## Running Tests

```bash
# All tests
pytest

# With coverage report
pytest --cov=svgraph --cov-report=term-missing

# Specific test file
pytest tests/unit/test_parser.py -v
```

## Code Style

- Follow PEP 8
- Use type hints where practical
- Keep functions focused and small
- Add docstrings for public functions

## Pull Request Process

1. Fork the repository
2. Create a feature branch (`git checkout -b feat/my-feature`)
3. Make your changes with tests
4. Ensure all tests pass (`pytest`)
5. Update documentation if needed
6. Submit a pull request

## Commit Convention

Use conventional commits:
- `feat:` new feature
- `fix:` bug fix
- `docs:` documentation changes
- `test:` test changes
- `refactor:` code refactoring
