a=input("enter a single character:")
if len(a)!=1 or not a.isalpha():
    print("invalid input.")
else:
    a = a.lower()
    if a in 'aeiou':
        print(a,"is a vowel")
    else:
        print(a,"is a consonant")


'''
output
******
enter a single character:g
g is a consonant

enter a single character:4
invalid input.
'''