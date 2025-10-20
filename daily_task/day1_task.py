#print name, age, favourite hobby
name = "Nuba Shaikh"
age = 22
hobby = "singing"
print("My name is",name)
print("I am",age,"years old")
print("My favourite hobby is",hobby)

# Sum of two number
a = int(input("Enter a first number:"))
b = int(input("Enter a second number:"))
Result = (a + b)
print("sum:", Result)

# Swap two number without using third variable
a = "Nuba"
b = "Shaikh"
(a,b)=(b,a)
print(a,b)

# check if a number is even or odd
Number = int(input("Enter a number:"))
if Number % 2 == 0:
    print("Your Number is Even")
else:
    print("Odd")


# Program to calculate area & perimeter of rectangle, circle, triangle
import math
print("Choose a Shape")
print("1.Rectangle")
print("2.circle")
print("3.triangle")
choice=int(input("Enter your choice:"))
if choice == 1:
    length = float(input("Enter length of rectangle:"))
    breadth = float(input("Enter breadth of reactangle:"))
    area = length * breadth
    perimeter = 2 * (length + breadth)
    print("The area of rectangle is:", area)
    print("The perimeter of rectangle is:", perimeter)
elif choice == 2:
    Radius = float(input("Enter the radius of circulr"))
    circle_area = math.pi*(Radius**2)
    circle_perimeter = 2 * math.pi * Radius
    print("The area of circle is:", circle_area)
    print("The perimeter of circlr is:", circle_perimeter)
elif choice == 3:
    base = float(input("Enter the base:"))
    height = float(input("Enter the height:"))
    triangle_area = 1/2 * (base*height)
    perimeter = math.sqrt(base**2 + height**2)
    triangle_perimeter = base + height + perimeter
    print("The area of triangle:", triangle_area)
    print("The parimeter of triangle:", triangle_perimeter)
else:
    print("Invalid Choice")


 #Basic calculator

num_1=float(input("Enter first number:"))
num_2=float(input("Enter second number:"))
operator=input("Enter operator(+,-,*,/):")

if operator == "+":
    print("Result:", num_1 + num_2)
elif operator == "-":
    print("Result:", num_1 - num_2)
elif operator == "*":
    print("Result:", num_1 * num_2)
elif operator == "/":
    print("Result:", num_1 / num_2)
else:
    print("Invald operator:")

# Write a program to calculate simple and compound interest
Principal=float(input("Enter a amount you invested:"))
Rate=float(input("Enter a rate of interese(%):"))
Time=float(input("Enter time(in year):"))
Simple_interest=(Principal*Rate*Time)/100
Compound_interest=(Principal)*(1+(Rate/100))**Time-Principal
print("simple interest is:", Simple_interest)
print("compound interest is:", Compound_interest)