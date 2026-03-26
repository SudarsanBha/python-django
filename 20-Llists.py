names = ["Sudarsan", "Sid", "Bhandari", "Chelsea", "Nepal", "Poland"]
print(names[3])
print(names[1:3])
print(names[2: ])
print(names[ :4])
names[0] = "Sudarshan"
print(names)

#Write a programme tofind the largest number in a list.
numbers = [3, 6, 8, 3, 10, 1, 20]
max = numbers[0]

for number in numbers:
    if number > max:
        max = number
print(max)