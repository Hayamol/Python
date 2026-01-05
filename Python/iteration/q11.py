
n=int(input("enter a number:"))
a=0
b=1
i=0
while i<n:
    print(a)
    temp=a
    a=b
    b=temp+b
    i+=1

'''
output
******
enter a number:5
0
1
1
2
3
'''