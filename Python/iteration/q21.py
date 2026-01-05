n= int(input("enter a number:"))
sum=0
while n>0:
    digit = n%10
    if digit%2!=0:
        sum+=digit
    n//=10
print("sum of odd digit:",sum)

"""
output
******
enter a number:3671
sum of odd digit: 11

"""