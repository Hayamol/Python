
n=int(input("enter a number of elements:"))
sum =0
for i in range(n):
    num=int(input("enter a number:"))
    if num%2 !=0:
        sum+=num
print("sum of odd numbers=",sum)


'''
output
******
enter a number of elements:5
enter a number:2
enter a number:5
enter a number:4
enter a number:9
enter a number:1
sum of odd numbers= 15

'''