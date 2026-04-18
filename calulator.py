from math import *

def triangle():
    for i in range(4):
        print("*",end="")
        if i != 3:
            print((" " * i) + "*",end="")
        else:
            print(("*" * i) + "*",end="")
        print()

triangle()

def triangle_surface():
    base = int(input("Base: "))
    height = int(input("Height: "))

    print((base * height) / 2)

def square_surface():
    length = int(input("Length: "))

    print(length ** 2)

print()
print("Surface calculator")
print("1. Square")
print("2. Triangle")
shape = int(input("Which sheep: "))

if shape == 1:
    square_surface()
elif shape == 2:
    triangle_surface()