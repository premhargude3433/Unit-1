def circle_area(radius):
    return 3.14 * radius * radius


def rectangle_area(length, width):
    return length * width


def triangle_area(base, height):
    return 0.5 * base * height

import shapes

print("1. Circle")
print("2. Rectangle")
print("3. Triangle")

choice = int(input("Enter your choice: "))

if choice == 1:
    r = float(input("Enter radius: "))
    area = shapes.circle_area(r)
    print(area)

elif choice == 2:
    l = float(input("Enter length: "))
    w = float(input("Enter width: "))
    area = shapes.rectangle_area(l, w)
    print(area)

elif choice == 3:
    b = float(input("Enter base: "))
    h = float(input("Enter height: "))
    area = shapes.triangle_area(b, h)
    print(area)

else:
    print("Invalid choice")