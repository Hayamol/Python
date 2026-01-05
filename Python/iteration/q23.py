1.
n=int(input("enter the number of rows:"))
for i in range(1,n+1):
    print(" "*(n-i)+"*"*(2*i-1))

"""
output
*****
enter the number of rows:5
    *
   ***
  *****
 *******
*********
"""


2.

n=int(input("enter number of rows:"))
for i in range(1,n+1):
    print(" "*(n-i),end=" ")
    ch='A'
    for j in range(i):
        print(ch,end=" ")
        ch =chr(ord(ch)+1)
    print()

    """
    output
    *******
    enter number of rows:5
     A 
    A B
   A B C
  A B C D
 A B C D E
    """


3.


n=int(input("enter number of rows:"))
for i in range(1,n+1):
    print(" "*(n-i),end=" ")
    for j in range(1,i+1):
        print(j,end=" ")

    print()


"""
output
*******
enter number of rows:5
     1 
    1 2
   1 2 3
  1 2 3 4
 1 2 3 4 5

"""


4.


n=int(input("enter number of rows:"))
for i in range(n,0,-1):
    print(" "*(n-i)+"*"*(2*i-1))


"""
output
******
enter number of rows:5
*********
 *******
  *****
   ***
    *

"""


5.

n=int(input("enter the number of rows:"))
for i in range(1,n+1):
    for j in range(1,i+1):
        print(j,end=" ")
    print()



"""
output
******
enter the number of rows:5
1 
1 2
1 2 3
1 2 3 4
1 2 3 4 5
"""


6.

n=int(input("enter number of rows:"))
ch='A'
for i in range(1,n+1):
    print((ch + " ")*i)
    ch = chr(ord(ch)+1)


"""
output
******
enter number of rows:5
A 
B B 
C C C 
D D D D
E E E E E

"""

7.


n=5
for i in range(n,0,-1):
    print("* "*i)


"""
output
******
* * * * * 
* * * * 
* * *
* *
*

"""

8.

n=5
for i in range(n,0,-1):
    for j in range(1,i+1):
        print(j,end=" ")
    print()

"""
output
*****
1 2 3 4 5 
1 2 3 4 
1 2 3
1 2
1

"""


9.

n=4
num=1
for i in range(1,n+1):
    for j in range(i):
        print(num,end=" ")
        num+=1
    print()

"""
output
*****
1 
2 3 
4 5 6
7 8 9 10
"""

10.
n=4
for i in range(1,n+1):
    print("* "*i)



"""
output

* 
* * 
* * *
* * * *


"""