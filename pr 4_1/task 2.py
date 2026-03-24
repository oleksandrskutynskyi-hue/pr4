numbers = [-42, 7, 0, -15, 88, -3, 12, -91, 54, -20, 0, 33,
           -67, 5, -11, 99, -4, 26, -8, 14]

# тільки парні
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))

# тільки парні додатні
even_positive = list(filter(lambda x: x % 2 == 0 and x > 0, numbers))

# числа більші за 50
greater_than_50 = list(filter(lambda x: x > 50, numbers))

print("Парні числа:", even_numbers)
print("Парні додатні числа:", even_positive)
print("Числа більші за 50:", greater_than_50)
