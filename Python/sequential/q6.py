
import math
print("enter sides of triangle:")
a = float(input("enter side a:"))
b = float(input("enter side b:"))
c = float(input("enter side c:"))
p = a+b+c
s=p/2
area = math.sqrt(s*(s-a)*(s-b)*(s-c))
print("Perimeter of the triangle:",p)
print("Area of the trianle is:",area)


'''
output
******
enter sides of triangle:
enter side a:3
enter side b:4
enter side c:5
Perimeter of the triangle: 12.0
Area of the trianle is: 6.0 
'''