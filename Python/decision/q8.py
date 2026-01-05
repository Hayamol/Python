password = input("enter your password:")
length = len(password)
if length<6:
    print("password strength is 'Weak'")
elif 6<=length<=10:
    print("password strength is'Medium'")
else:
    print("password strength is'Strong'")


'''
output
******
enter your password:gopika123
password strength is'Medium'
'''