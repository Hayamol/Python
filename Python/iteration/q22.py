
n= int(input("enter a number:"))
odd_sum=0
even_sum=0
while n>0:
    digit = n%10
    if digit%2!=0:
        odd_sum+=digit
    else:
        even_sum+=digit
    n//=10
diff = odd_sum - even_sum
print("sum of odd digit:",odd_sum)
print("sum of even digit:",even_sum)
print("difference (odd-even):",diff)

"""
output
*******
enter a number:78231
sum of odd digit: 11
sum of even digit: 10
difference (odd-even): 1
"""