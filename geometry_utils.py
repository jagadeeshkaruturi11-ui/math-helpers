"""Geometry utility functions for mathematical calculations."""

import math

def calculate_circle_area(radius):
    """Calculate the area of a circle given radius."""
    if radius <= 0:
        raise ValueError("Radius must be positive")
    return math.pi * radius ** 2

def calculate_rectangle_area(length, width):
    """Calculate the area of a rectangle."""
    if length <= 0 or width <= 0:
        raise ValueError("Dimensions must be positive")
    return length * width

def calculate_triangle_area(base, height):
    """Calculate the area of a triangle."""
    if base <= 0 or height <= 0:
        raise ValueError("Base and height must be positive")
    return (base * height) / 2

def calculate_distance(x1, y1, x2, y2):
    """Calculate Euclidean distance between two points."""
    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
