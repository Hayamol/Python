a=int(input("enter the first number:"))
b=int(input("enterthe second number:"))
if b==0:
    print("Division by zero is not possible.")
elif a%b==0:
    print(a,"is completely divisible by ",b)
else:
    print(a,"is not completely divisible by ",b)


'''
output
*******
enter the first number:10
enterthe second number:2
10 is completely divisible by  2
'''