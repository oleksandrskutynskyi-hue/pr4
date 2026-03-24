users = [
    ("Ivan", 25),
    ("Olena", 19),
    ("Petro", 30),
    ("Anna", 22)
]

# сортування за ім’ям
sorted_by_name = sorted(users, key=lambda user: user[0])

# сортування за віком
sorted_by_age = sorted(users, key=lambda user: user[1])

print("Сортування за ім’ям:")
for name, age in sorted_by_name:
    print(f"{name} - {age}")

print("\nСортування за віком:")
for name, age in sorted_by_age:
    print(f"{name} - {age}")