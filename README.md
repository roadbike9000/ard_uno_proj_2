# ard_uno_proj_2

Project 2 Spaceship Interface

## Installation

1. Create and activate virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate  # On macOS/Linux
# .venv\Scripts\activate  # On Windows
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

```python
from src.ard_uno_proj_2 import main

# Your usage example here
```

## Development

### Running Tests

```bash
# Run all tests
pytest tests/

# Run unit tests only
pytest tests/unit/

# Run functional tests only
pytest tests/func/

# Run with coverage
pytest --cov=src/ard_uno_proj_2 tests/
```

### Code Formatting

```bash
# Format code with black
black src/ tests/

# Check style with flake8
flake8 src/ tests/

# Sort imports
isort src/ tests/

# Type checking
mypy src/
```

### Code Quality

```bash
# Run pylint
pylint src/ard_uno_proj_2
```

## Project Structure

```
ard_uno_proj_2/
├── src/ard_uno_proj_2/  # Source code
├── tests/               # Test files
│   ├── unit/           # Unit tests
│   └── func/           # Functional tests
├── docs/                # Documentation
└── requirements.txt     # Dependencies
```

## Author

Jeff Smathers using Claude  <roadbike.rjs@gmail.com>

## Version

0.1.0
