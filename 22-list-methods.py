# numbers = [2, 3, 5, 8, 4, 9, 9]

# print(numbers.count(9))

# numbers.append(20)
# numbers.sort()
# numbers.reverse()
# print(numbers)

# numbers.insert(0, 200)
# numbers.remove(5)
# numbers.pop()
# numbers.index(8)
# print(9 in numbers)

# print(numbers)

# numbers.clear()
# print(numbers)

# Write a program to remove dupliate in a list.
numbers = [2, 2, 4, 6, 3, 4, 6, 1]

uniques = []
for number in numbers:
    if number not in uniques:
        uniques.append(number)
print(uniques)