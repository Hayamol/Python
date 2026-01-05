
x = int(input("enter the value of x:"))
n = int(input("enter the value of n:"))

power =1
sum_series=1
fact=1

for i in range(1,n+1):
    fact=fact*i
    power = power *x
    sum_series = sum_series+power/fact
print("sum of series=",sum_series)


"""
output
*****
enter the value of x:2
enter the value of n:3
sum of series= 6.333333333333333

"""