#How to handle error in Python.
# try:
#     age = int(input("Age: "))
#     print(age)
# except ValueError:
#     print("Invalid Value")

try:
    age= int(input("Age: "))
    income = 20000
    risk = income/age
    print(age)
except ValueError:
    print("Invalid value")
except ZeroDivisionError:
    print("Age cant not be 0")