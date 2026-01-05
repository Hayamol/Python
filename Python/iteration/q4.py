
a=int(input("enter the first term:"))
d=int(input("enter the common difference:"))
n=int(input("enterr the value of n:"))

print("arithmetic progression:")
for i in range(n):
    term=a+i*d
    print(term)

'''
output
******
enter the first term:2
enter the common difference:3
enterr the value of n:5
arithmetic progression:
2
5
8
11
14

'''