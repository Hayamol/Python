

n= int(input("enter a number:"))
temp =n
rev =0
while n>0:
    digit = n%10
    rev = rev*10+digit
    n//=10
if temp == rev:
    print(temp,"is a palindrome number")
else:
    print(temp,"is not a palindrome number")

"""
output
*****
enter a number:676
676 is a palindrome number
"""
