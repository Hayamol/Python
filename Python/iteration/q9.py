
n=int(input("enter a number:"))
sum_factors =0
for i in range(1,n):
    if n%i==0:
        sum_factors+=i
if sum_factors == n:
    print(n,"is a perfect number")
else:
    print(n,"is not a perfect number")


'''
output
******
enter a number:28
28 is a perfect number

'''