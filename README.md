# Suffix Tree

Freestyle implementation of https://arxiv.org/pdf/2411.04975.
Current status: `Working baseline implementation of suffix tree specification in python, as described in the paper (without distinction between global and local trees).`.

## Requirements
- Python 3.10+

## Setup
```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .[dev]
```

## Linting & Formatting
- Ruff (lint + import sorting):
```bash
ruff check . --fix & ruff format .
```
- Black (format):
```bash
black .
```

## Tests
```bash
pytest -q
```

## Example
Run the demo that builds a tree and generates a candidate continuation:
```bash
python run.py
```

Data used by the demo: `data/karamazov.txt`.
