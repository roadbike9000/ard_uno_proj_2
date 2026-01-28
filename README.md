# ard_uno_proj_2

Project 2 Spaceship Interface

An Arduino project implementing an interactive LED control system with a push button, accompanied by a Python package for development tooling.

## Hardware

**Components:**
- 1x Arduino UNO
- 1x Green LED (status indicator)
- 2x Red LEDs (alert indicators)
- 1x Push button
- 1x 10kΩ resistor (pull-down for button)
- 3x 220Ω resistors (LED current limiting)

**Behavior:**
- Button not pressed: Green LED on, red LEDs off
- Button pressed: Green LED off, red LEDs blink alternately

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
pip install -e .
```

## Usage

### Python CLI

```bash
# Basic usage
python -m ard_uno_proj_2.main "Hello World"

# With verbose output
python -m ard_uno_proj_2.main "Hello World" --verbose

# Show help
python -m ard_uno_proj_2.main --help
```

### Python API

```python
from ard_uno_proj_2 import Core, validate_input

# Validate input before processing
user_input = "Hello World"
if validate_input(user_input):
    processor = Core(user_input)
    result = processor.process()
    print(result)  # Output: Processed: Hello World
```

### Arduino

Upload `arduino/spaceship_interface/spaceship_interface.ino` to your Arduino UNO using the Arduino IDE.

## Development

### Running Tests

```bash
# Run all tests
pytest

# Run unit tests only
pytest tests/unit/

# Run functional tests only
pytest tests/func/

# Run with coverage
pytest --cov=ard_uno_proj_2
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

### Pre-commit Hooks

```bash
# Install hooks
pre-commit install

# Run all hooks manually
pre-commit run --all-files
```

## Project Structure

```
ard_uno_proj_2/
├── arduino/                     # Arduino firmware
│   └── spaceship_interface/     # Main sketch
├── src/ard_uno_proj_2/          # Python source code
│   ├── __init__.py              # Package exports
│   ├── core.py                  # Core processing class
│   ├── utils.py                 # Validation utilities
│   └── main.py                  # CLI entry point
├── tests/                       # Test suite
│   ├── unit/                    # Unit tests
│   └── func/                    # Functional tests
├── docs/                        # Documentation
├── requirements.txt             # Dependencies
└── pyproject.toml               # Project configuration
```

## Author

Jeff Smathers <roadbike.rjs@gmail.com>

## Version

0.1.0
