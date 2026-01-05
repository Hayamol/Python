a=float(input("enter coefficient a: "))
b=float(input("enter coefficient b:"))
c=float(input("enter coefficient c:"))
d= b**2 - 4*a*c
if d > 0:
    print("The equation has two real and distinct roots.")
elif d == 0:
    print("The equation has two real and equal roots.")
else:
    print("The equation has complex roots.")



'''
output
*******
enter coefficient a: 1
enter coefficient b:-5
enter coefficient c:6
The equation has two real and distinct roots.
'''