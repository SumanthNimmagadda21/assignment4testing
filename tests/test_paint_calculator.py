import pytest
from src.paint_calculator import PaintCalculator


class TestPaintCalculator:
    """Test cases for PaintCalculator class"""
    
    def test_calculate_triangle_area(self):
        """Test triangle area calculation"""
        calculator = PaintCalculator()
        
        # Test case 1: 3m x 2m rectangle
        # Triangle base = 1/3 * 3 = 1m
        # Triangle height = 2m (rectangle width)
        # Area = 0.5 * base * height = 0.5 * 1 * 2 = 1 sq meter
        area = calculator.calculate_triangle_area(3.0, 2.0)
        assert area == 1.0
        
    def test_calculate_rectangle_area(self):
        """Test rectangle area calculation"""
        calculator = PaintCalculator()
        
        # 3m x 2m rectangle should have area 6 sq meters
        area = calculator.calculate_rectangle_area(3.0, 2.0)
        assert area == 6.0
        
    def test_calculate_paint_for_single_copy(self):
        """Test paint calculation for single copy"""
        calculator = PaintCalculator()
        
        # Single copy: 3m x 2m rectangle
        paint_needed = calculator.calculate_paint_for_single_copy(
            3.0, 2.0, 10.0  # 10 sq meters per liter coverage
        )
        # Triangle area = 1 sq meter
        # Paint needed = 1 / 10 = 0.1 liters
        assert paint_needed == 0.1
        
    def test_calculate_paint_for_multiple_copies(self):
        """Test paint calculation for multiple copies"""
        calculator = PaintCalculator()
        
        # 5000 copies: 3m x 2m rectangle
        total_paint = calculator.calculate_paint(
            copies=5000,
            rectangle_length=3.0,
            rectangle_width=2.0,
            paint_coverage_per_liter=10.0
        )
        # Single copy needs 0.1 liters
        # 5000 copies need 500 liters
        assert total_paint == 500.0
        
    def test_invalid_inputs(self):
        """Test handling of invalid inputs"""
        calculator = PaintCalculator()
        
        with pytest.raises(ValueError):
            calculator.calculate_paint(
                copies=-1,
                rectangle_length=3.0,
                rectangle_width=2.0,
                paint_coverage_per_liter=10.0
            )
            
        with pytest.raises(ValueError):
            calculator.calculate_paint(
                copies=100,
                rectangle_length=-3.0,
                rectangle_width=2.0,
                paint_coverage_per_liter=10.0
            )
            
    def test_zero_dimensions(self):
        """Test handling of zero dimensions"""
        calculator = PaintCalculator()
        
        with pytest.raises(ValueError):
            calculator.calculate_paint(
                copies=100,
                rectangle_length=0,
                rectangle_width=2.0,
                paint_coverage_per_liter=10.0
            )
