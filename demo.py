#!/usr/bin/env python3
"""
Demonstration script for Assignment 4: Paint Calculator
This script demonstrates the solution to the assignment problem.
"""

from src.paint_calculator import PaintCalculator


def demonstrate_assignment_solution():
    """Demonstrate the solution to Assignment 4 problem."""
    print("=" * 60)
    print("ASSIGNMENT 4: MODERNISTIC ART PAINT CALCULATOR")
    print("=" * 60)
    print()
    
    # Problem scenario from assignment
    print("Problem Scenario:")
    print("A client wants 5000 copies of artwork")
    print("Rectangle size: 3m x 2m")
    print("Triangle base = 1/3 of rectangle length = 1m")
    print()
    
    # Calculate solution
    calculator = PaintCalculator()
    
    copies = 5000
    length = 3.0  # meters
    width = 2.0   # meters
    coverage = 10.0  # square meters per liter
    
    # Perform calculations
    triangle_area = calculator.calculate_triangle_area(length, width)
    paint_per_copy = calculator.calculate_paint_for_single_copy(length, width, coverage)
    total_paint = calculator.calculate_paint(copies, length, width, coverage)
    
    # Display results
    print("SOLUTION:")
    print("-" * 40)
    print(f"Rectangle dimensions: {length}m × {width}m")
    print(f"Rectangle area: {calculator.calculate_rectangle_area(length, width)} sq meters")
    print(f"Triangle base: {length/3:.2f}m (1/3 of rectangle length)")
    print(f"Triangle height: {width}m (rectangle width)")
    print(f"Triangle area per copy: {triangle_area:.2f} sq meters")
    print(f"Paint needed per copy: {paint_per_copy:.2f} liters")
    print(f"Total paint for {copies} copies: {total_paint:.2f} liters")
    print()
    
    # Additional examples
    print("ADDITIONAL EXAMPLES:")
    print("-" * 40)
    
    examples = [
        (1000, 4.0, 3.0, 8.0),
        (2500, 2.5, 1.5, 12.0),
        (10000, 6.0, 4.0, 15.0)
    ]
    
    for copies, length, width, coverage in examples:
        paint = calculator.calculate_paint(copies, length, width, coverage)
        print(f"{copies} copies, {length}m×{width}m, {coverage} sqm/L → {paint:.1f} liters")
    
    print()
    print("=" * 60)
    print("ASSIGNMENT 4 COMPLETED SUCCESSFULLY!")
    print("=" * 60)


if __name__ == "__main__":
    demonstrate_assignment_solution()
