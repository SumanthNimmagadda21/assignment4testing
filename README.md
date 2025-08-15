# Assignment 4: Paint Calculator for Modernistic Art

## Problem Description
This application calculates the amount of paint required for mass-producing a modernistic painter's work. The artwork consists of triangles within rectangles, where the base of each triangle is always 1/3 of the rectangle's length.

## Features
- Calculate paint required for given number of copies
- Support for custom rectangle dimensions
- Triangle area calculation based on rectangle proportions
- Paint quantity estimation

## Usage
```python
from paint_calculator import PaintCalculator

calculator = PaintCalculator()
paint_needed = calculator.calculate_paint(
    copies=5000,
    rectangle_length=3.0,  # meters
    rectangle_width=2.0,   # meters
    paint_coverage_per_liter=10.0  # square meters per liter
)
```

## Development
This project uses Test Driven Development (TDD) methodology.

## Testing
Run tests with:
```bash
python -m pytest tests/
