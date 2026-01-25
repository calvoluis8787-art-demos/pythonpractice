import math

radius = float(input("Enter the radius of a circle: "))

area = math.pi * radius ** 2
perimeter = 2 * math.pi * radius

print(f"Area: {area:.2f}")
print(f"Perimeter: {perimeter:.2f}")
