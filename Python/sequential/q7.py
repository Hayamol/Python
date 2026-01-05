
sec = int(input("enter the seconds:"))
hours = sec//3600
minutes =(sec%3600)//60
rem_sec = sec%60
print("Time =",hours,":",minutes,":",rem_sec)


'''
output
*******
enter the seconds:4000
Time= 1 : 6 : 40
'''