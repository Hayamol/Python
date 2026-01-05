

n=int(input("enter a number:"))
temp=n
digits=len(str(n))
sum=0
while temp>0:
    digit = temp%10
    sum += digit**digits
    temp=temp//10
if sum==n:
    print(n,"is an armstrong number")
else:
    print(n,"is not an armstrong number")


'''
output
******
enter a number:153
153 is an armstrong number

'''
