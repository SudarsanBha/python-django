#If the tempreature is greater than 30, its a hot day.
#Otherwise, if the tempreature is lless than 10, its a cold day.
#Otherwise, its a normal day.

tempreature = 30

if tempreature > 30:
    print("It's a hot day.")
elif tempreature < 10:
    print("Its a cold day.")
else:
    print("It's a normal day.")

# If name is less than 3 characters long, name must be at least 3 characters.
# Otherwise if it's more than 50 characters long, name can be maximum of 50 characters.
#Otherwise, name looks good.

name = "Sudarsan Bhandari"

if len(name) < 3:
    print("Name must be at least 3 characters.")
elif len(name) > 50:
    print("Name can be maximum of 50 characters.")
else:
    print("Name looks good.")