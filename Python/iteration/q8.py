
n=int(input("enter a number:"))
print("factors of ",n,"are:")
for i in range(1,n+1):
    if n%i==0:
        print(i)


'''
output
******
enter a number:12
factors of  12 are:
1
2
3
4
6
12

'''