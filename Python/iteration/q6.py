
a=int(input("enter the starting number:"))
b=int(input("enter the ending number:"))
print("Even numbers:")
for i in range(a,b+1):
    if i%2==0:
        print(i)

'''
output
******

enter the starting number:3
enter the ending number:14
Even numbers:
4
6
8
10
12
14
'''