# String Calculator TDD Kata

This project demonstrates Test-Driven Development (TDD) principles by implementing a String Calculator following the TDD kata requirements.

## Requirements

The String Calculator should have a method `add(string numbers)` that:

1. Returns 0 for empty string
2. Returns the number for single number input
3. Returns sum for comma-separated numbers
4. Handles newlines as delimiters
5. Supports custom delimiters with `//[delimiter]\n[numbers...]` syntax
6. Throws exception for negative numbers with descriptive message

## TDD Approach

This implementation follows strict TDD principles:
- Red: Write failing test
- Green: Write minimal code to pass
- Refactor: Clean up code while keeping tests green

Each commit represents one complete TDD cycle.

## Running Tests

```bash
python -m pytest test_string_calculator.py -v
```

## Project Structure

- `string_calculator.py`: Main implementation
- `test_string_calculator.py`: Test suite
- `requirements.txt`: Dependencies 