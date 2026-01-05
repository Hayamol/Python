num = int(input("enter a two-digit number:"))
a=num//10
b=num%10
if a<b:
    print("the larger digit is:",b)
elif a>b:
    print("the larger digit is:",a)
else:
    print("both digits are equal")


'''
output
*******
enter a two-digit number:63
the larger digit is: 6
'''