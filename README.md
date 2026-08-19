# Random Number Generator

A clean Python-based random number generator with a command-line interface.

## Features

- Generate random integers
- Generate random floating-point numbers
- Generate multiple random numbers
- Generate unique numbers without repeats
- Randomly select an item from a list
- Generate random strings
- Support for reproducible results using a seed
- Automated tests using pytest

## Installation

Clone the repository and install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### Random Integer
Generate a random integer between 1 and 100:

```bash
python -m rng.cli int --min 1 --max 100
```

### Random Float
Generate a random floating-point number between 0 and 1 with 3 decimal places:

```bash
python -m rng.cli float --min 0 --max 1 --precision 3
```

### Random List
Generate five unique random numbers between 1 and 50:

```bash
python -m rng.cli list --min 1 --max 50 --count 5 --unique
```

### Random Choice
Randomly select one item from a list:

```bash
python -m rng.cli choice --items apple banana cherry
```

### Random String
Generate a random 12-character string:

```bash
python -m rng.cli string --length 12
```

### Reproducible Results
Use a seed when the same random result needs to be reproduced:

```bash
python -m rng.cli int --min 1 --max 100 --seed 42
```

## Testing

The project includes 10 automated tests covering:

- Random integer generation and range validation
- Random list generation and uniqueness
- Seed-based reproducibility
- Random string length
- Additional generator and CLI behaviour

Run the complete test suite with:

```bash
pytest -v

## Project Structure

```text
random-number-generator/
├── rng/
│   ├── __init__.py
│   ├── generator.py
│   └── cli.py
├── tests/
│   └── test_generator.py
├── .gitignore
├── pytest.ini
├── requirements.txt
└── README.md
```

## License

This project is licensed under the MIT License.