# Q.2 (d) Area of a given shape (rectangle, triangle and circle)
import math

shape = input("Enter shape (rectangle / triangle / circle): ").strip().lower()

if shape == "rectangle":
    l = float(input("Enter length: "))
    w = float(input("Enter width: "))
    print("Area of Rectangle:", l * w)
elif shape == "triangle":
    b = float(input("Enter base: "))
    h = float(input("Enter height: "))
    print("Area of Triangle:", 0.5 * b * h)
elif shape == "circle":
    r = float(input("Enter radius: "))
    print("Area of Circle:", round(math.pi * r * r, 2))
else:
    print("Invalid shape!")
