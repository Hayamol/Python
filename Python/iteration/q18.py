

n=int(input("enter a number:"))
sum =0
while n>0:
    digit = n%10
    sum+=digit
    n//=10
print("sum of digits =",sum)

"""
output
*******
enter a number:652
sum of digits = 13

"""
