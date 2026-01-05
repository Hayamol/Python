units=int(input("entr units consumed:"))
if units<=200:
    bill= units*0.5
elif 201<= units <=400:
    bill = 100+(units-200)*0.65
elif 401<= units <=600:
    bill =230+(units-400)*0.80
else :
    bill = 425+(units-600)*1.25