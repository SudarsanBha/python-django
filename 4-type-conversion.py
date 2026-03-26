# int()
# float()
# bool()


#ask a year we were born, calculate the age and print.
birth_year = input('Birth year: ')
print(type(birth_year))
age = 2026 - int(birth_year)
print(type(age))
print(age)

#Ask a user their weight( in pounds), and convert it to kilograms and print on the terminal.
weight_lbs = input('Weight_lbs: ')
weight_kg = int(weight_lbs) * 0.45
print(weight_kg)