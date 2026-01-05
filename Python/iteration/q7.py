
n=int(input("enter the value of n:"))
if n%2!=0:
    n-=1
print("even numbers in reverse order:")
while n>=2:
    print(n)
    n-=2



'''
output
*******
enter the value of n:10
even numbers in reverse order:
10
8
6
4
2
'''