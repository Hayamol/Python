

n= int(input("enter a number:"))
rev =0
while n>0:
    digit = n%10
    rev = rev*10+digit
    n//=10
print("reversed number =",rev)

"""
output
*******
enter a number:947
reversed number = 749
"""
