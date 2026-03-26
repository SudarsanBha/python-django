#If its hot, Its a hot day, drink plenty of water.
# Otherwise if its cold, its a cold day, wear warm cloths,
#Otherwise, its a lovely day.

is_hot = False
is_cold = False
if is_hot:
    print("It's a hot day")
    print("Drink plenty of water")
elif is_cold:
    print("It's a cold day")
    print("wear warm cloths")
else:
    print("Its a lovely day")
print("Enjoy your day")

#Price of a house is $1m.
#If buyer has good credit,
#they need to put down 10%
#otherwise
#they need to put doen 20%
#print the down payment

price = 1000000
has_good_credit = True

if has_good_credit:
    down_payment = 0.1 * price
else:
    down_payment = 0.2 * price
print(f"Down Payment: ${down_payment}")