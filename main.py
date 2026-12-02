from graphics import rectangle

print("\nRECTANGLE")
print("area:",rectangle.area(10, 5))
print("perimeter:",rectangle.perimeter(10, 5))

from graphics import circle
print("\nCIRCLE")
print("area:",circle.area(7))
print("perimeter:",circle.perimeter(7))


from graphics.three_d_graphics.cuboid import *
print("\nCUBOID")
print("area:", area(5, 4, 3))
print("perimeter:", perimeter(5, 4, 3))

from graphics.three_d_graphics import sphere
print("\nSPHERE")
print("area:",sphere.area(7))
print("perimeter:",sphere.perimeter(7))