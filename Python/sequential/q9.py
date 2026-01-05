
a=int(input("enter first number:"))
b=int(input("enter second number:"))
print("before swapping:")
print("a=",a)
print("b=",b)
a=a+b
b=a-b
a=a-b
print("after swapping:")
print("a=",a)
print("b=",b)

'''
output
*****
enter first number:8
enter second number:2
before swapping:
a= 8
b= 2
after swapping:
a= 2
b= 8
'''