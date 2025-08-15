#!/usr/bin/env python3
"""
Main entry point for the Paint Calculator application.
"""

import sys
from src.paint_calculator import PaintCalculator


def main():
    """Main function to run the paint calculator."""
    print("=== Modernistic Art Paint Calculator ===")
    print()
    
    try:
        # Get user input
        copies = int(input("Enter number of copies: "))
        length = float(input("Enter rectangle length (meters): "))
        width = float(input("Enter rectangle width (meters): "))
        coverage = float(input("Enter paint coverage (sq meters per liter): "))
        
        # Calculate paint needed
        calculator = PaintCalculator()
        total_paint = calculator.calculate_paint(
            copies=copies,
            rectangle_length=length,
            rectangle_width=width,
            paint_coverage_per_liter=coverage
        )
        
        # Display results
        print()
        print("=== Results ===")
        print(f"Number of copies: {copies}")
        print(f"Rectangle dimensions: {length}m x {width}m")
        print(f"Triangle area per copy: {calculator.calculate_triangle_area(length, width):.2f} sq meters")
        print(f"Total paint needed: {total_paint:.2f} liters")
        
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except KeyboardInterrupt:
        print("\nCalculation cancelled.")
        sys.exit(0)


if __name__ == "__main__":
    main()
