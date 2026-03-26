# customer = {
#     "name" : "Sudarsan",
#     "age": 30,
#     "is_verified": True
# }
# print(customer["name"])

# print(customer.get("name"))
# print(customer.get("birthdate", "26 oct 1993"))

# customer["name"] = "Sudarsan Bhandari"
# print()

phone = input("phone: ")
digit_mapping = {
    "1": "One",
    "2": "Two",
    "3": "Three",
    "4": "Four"
}
output = ""
for character in phone:
    output += digit_mapping.get(character, "!") + " "
print(output)