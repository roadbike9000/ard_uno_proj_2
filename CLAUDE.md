# CLAUDE.md

This file provides guidance for Claude Code when working with this repository.

## Project Overview

**ard_uno_proj_2** is a hybrid Python + Arduino project implementing the "Spaceship Interface" from Arduino Starter Kit Project 2. It consists of Arduino firmware for LED control and a Python package with CLI, validation, and processing utilities.

## Repository Structure

```
├── arduino/                        # Arduino hardware code
│   ├── spaceship_interface/        # Main firmware sketch
│   └── blink_specification.txt     # Hardware behavior spec
├── src/ard_uno_proj_2/             # Python package source
│   ├── __init__.py                 # Package exports (Core, validate_input)
│   ├── core.py                     # Core processing class
│   ├── utils.py                    # Validation utilities
│   └── main.py                     # CLI entry point
├── tests/                          # Test suite
│   ├── unit/                       # Unit tests (test_core.py, test_utils.py)
│   └── func/                       # Functional tests (test_integration.py)
└── docs/                           # Documentation
```

## Commands

### Running Tests
```bash
pytest                          # Run all tests
pytest tests/unit/              # Run unit tests only
pytest tests/func/              # Run functional tests only
pytest --cov=ard_uno_proj_2     # Run with coverage
```

### Linting and Formatting
```bash
black src/ tests/               # Format code
isort src/ tests/               # Sort imports
flake8 src/ tests/              # Lint code
mypy src/                       # Type check
```

### Pre-commit
```bash
pre-commit run --all-files      # Run all pre-commit hooks
```

### Installing the Package
```bash
pip install -e .                # Install in editable mode
pip install -e ".[dev]"         # Install with dev dependencies
```

### Using the CLI
```bash
python -m ard_uno_proj_2.main "input"           # Basic usage
python -m ard_uno_proj_2.main "input" --verbose # Verbose mode
```

## Code Style

- **Line length**: 79 characters max
- **Formatter**: black with Python 3.9/3.10/3.11 targets
- **Import sorting**: isort with black-compatible profile
- **Type hints**: Required, checked with mypy (Python 3.9 target)
- **Docstrings**: Google style with Args, Returns, Raises sections

## Arduino Hardware

**Pin Constants (defined in code):**
- `SWITCH_PIN` (2): Push button input (external 10kΩ pull-down)
- `GREEN_LED_PIN` (3): Green LED output
- `RED_LED_1_PIN` (4): Red LED #1 output
- `RED_LED_2_PIN` (5): Red LED #2 output

**Timing Constants:**
- `BLINK_INTERVAL`: 250ms
- `DEBOUNCE_DELAY`: 50ms

**Behavior (per spec):**
- Button not pressed: Green LED on, red LEDs off
- Button pressed: Green LED off, red LEDs blink alternately

**Features:**
- Button debouncing (50ms)
- Non-blocking LED timing using millis()

## Python API

```python
from ard_uno_proj_2 import Core, validate_input

# Validate input
if validate_input(user_input):
    core = Core(user_input)
    result = core.process()
```

## Testing Conventions

- Test files: `test_*.py`
- Test classes: `Test*`
- Test functions: `test_*`
- Unit tests go in `tests/unit/`
- Integration/functional tests go in `tests/func/`
- Shared fixtures defined in `tests/__init__.py`

## CI/CD

GitHub Actions runs on push/PR to main/master:
1. **Lint job**: black, isort, flake8, mypy (Python 3.11)
2. **Test job**: pytest with coverage on Python 3.9, 3.10, 3.11
3. Coverage uploaded to Codecov (Python 3.11 only)
