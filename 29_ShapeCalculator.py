# 29_ShapeCalculator.py
# Description: A Shape Calculator system with polymorphic area calculation for geometric shapes (Circle, Rectangle, Square)
# Author: Kushal Karre
# Date: 2026-12-25

'''
Shape Calculator Class
A comprehensive geometric shape system that demonstrates polymorphism:
• Base Shape class with abstract area calculation method
• Circle subclass - calculates area using radius (π × r²)
• Rectangle subclass - calculates area using length and width (length × width)
• Square subclass - calculates area using side length (side²)
• Dynamic method overriding for different shape types
• Support for calculating areas of multiple shapes polymorphically
'''

class Shape :

    def __init__(self):
        pass
    def area():
        pass

class Circle:
    
    def __init__(self):
        pass
            
    def area(self, radius):
        return 3.14 * radius * radius

class Rectangle:
    
    def __init__(self):
        pass
        
    def area(self, length, breadth):
        return length * breadth


class Triangle:
    
    def __init__(self):
        pass

    def area(self, length, height):
        return 0.5 * length * height


triangle = Triangle()
area = triangle.area(5,20)
print(f"{area}")

