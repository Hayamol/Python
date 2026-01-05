
a=int(input("enter the starting limit:"))
b=int(input("enter the ending limit:"))
print("prime numbers between ",a,"and",b,"are:")
for num in range(a,b+1):
    if num>1:
        is_prime = True
        for i in range(2,num):
            if num%i == 0:
                is_prime = False
                break

        if is_prime:
            print(num)


'''
output
*******
enter the starting limit:1
enter the ending limit:10
prime numbers between  1 and 10 are:
2
3
5
7

'''