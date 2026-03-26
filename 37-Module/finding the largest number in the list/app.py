#numbers = [10, 3, 6, 2]
# Initially we set the max numbers to 0 index.
#maximum = numbers[0]

#Looping through the list to get each number
#for number in numbers:

#checking the condtion if the current number is greater than the maximum
#    if number > maximum:

# In the new number is greater than maximum, set the new number as maximum number
#        maximum = numbers

#Print
#print(maximum)

# No function or class or modules, wrote it in a single app.py module.
#Organize it ti functions, classes, and modules.
# Write a function, call it find_max()
#Function should take a list return the largest number in that list.
# Put the function into seperate mdule.
# extract and put it in a module called utils.

import utils

numbers = [10, 3, 6, 2, 5]
maximum = utils.find_max(numbers)
print(maximum)

from utils import find_max

numbers = [2, 4, 6, 8, 39, 3, 4, 55]
maximum = find_max(numbers)
print(maximum)