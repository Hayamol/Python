

a=int(input("enter the starting limit:"))
b=int(input("enter thr ending limit:"))
for num in range(a,b+1):
    temp =num
    digits=len(str(num))
    sum=0
    while num>0:
        digit = num%10
        sum+=digit**digits
        num = num//10
    if temp==sum:
        print(temp)

'''
output
******
enter the starting limit:100
enter thr ending limit:1000
153
370
371
407
'''
