perc =int(input("enter the percentage of marks: "))
if perc >= 90:
    grade = "O (Outstanding)"
elif 85<= perc < 90:
    grade="A+ (Excellent)"
elif 80<= perc <85:
    grade = "A (Very Good)"
elif 70<= perc <80:
    grade = "B+ (Good)"
elif 60<= perc <70:
    grade = "B (Above Average)"
elif 50<= perc <60:
    grade = "C (Average)"
elif 45<= perc <50:
    grade = "P (Pass)"
else:
    grade = "F (Fail)"

print("percentage:",perc)
print("Grade:",grade)


'''
output
*******
enter the percentage of marks: 86
percentage: 86
Grade: A+ (Excellent)
'''