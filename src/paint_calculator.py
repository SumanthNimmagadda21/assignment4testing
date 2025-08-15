class PaintCalculator:
    """
    A calculator for determining paint requirements for modernistic art pieces.
    
    The artwork consists of triangles within rectangles where the triangle base
    is always 1/3 of the rectangle's length.
    """
    
    def calculate_triangle_area(self, rectangle_length: float, rectangle_width: float) -> float:
        """
        Calculate the area of a triangle within a rectangle.
        
        Args:
            rectangle_length: Length of the rectangle in meters
            rectangle_width: Width of the rectangle in meters
            
        Returns:
            Area of the triangle in square meters
        """
        triangle_base = rectangle_length / 3.0
        triangle_height = rectangle_width
        return 0.5 * triangle_base * triangle_height
    
    def calculate_rectangle_area(self, rectangle_length: float, rectangle_width: float) -> float:
        """
        Calculate the area of a rectangle.
        
        Args:
            rectangle_length: Length of the rectangle in meters
            rectangle_width: Width of the rectangle in meters
            
        Returns:
            Area of the rectangle in square meters
        """
        return rectangle_length * rectangle_width
    
    def calculate_paint_for_single_copy(self, rectangle_length: float, 
                                      rectangle_width: float, 
                                      paint_coverage_per_liter: float) -> float:
        """
        Calculate paint needed for a single copy.
        
        Args:
            rectangle_length: Length of the rectangle in meters
            rectangle_width: Width of the rectangle in meters
            paint_coverage_per_liter: Paint coverage in square meters per liter
            
        Returns:
            Paint needed in liters for one copy
        """
        triangle_area = self.calculate_triangle_area(rectangle_length, rectangle_width)
        return triangle_area / paint_coverage_per_liter
    
    def calculate_paint(self, copies: int, rectangle_length: float, 
                       rectangle_width: float, paint_coverage_per_liter: float) -> float:
        """
        Calculate total paint needed for multiple copies.
        
        Args:
            copies: Number of copies to produce
            rectangle_length: Length of the rectangle in meters
            rectangle_width: Width of the rectangle in meters
            paint_coverage_per_liter: Paint coverage in square meters per liter
            
        Returns:
            Total paint needed in liters
            
        Raises:
            ValueError: If any input parameter is invalid (negative or zero)
        """
        # Validate inputs
        if copies < 0:
            raise ValueError("Number of copies must be non-negative")
        if rectangle_length <= 0:
            raise ValueError("Rectangle length must be positive")
        if rectangle_width <= 0:
            raise ValueError("Rectangle width must be positive")
        if paint_coverage_per_liter <= 0:
            raise ValueError("Paint coverage must be positive")
        
        paint_per_copy = self.calculate_paint_for_single_copy(
            rectangle_length, rectangle_width, paint_coverage_per_liter
        )
        return paint_per_copy * copies
