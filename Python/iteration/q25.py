
n=int(input("enter value of n:"))
fact = 1
sum_series =0
for i in range(1,n+1):
    fact = fact*i
    sum_series =sum_series+(i/fact)
print("sum of series = ",sum_series)

"""
output
******

enter value of n:4
sum of series =  2.6666666666666665

"""