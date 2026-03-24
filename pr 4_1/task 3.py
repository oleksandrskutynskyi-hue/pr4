import math

def calculator():

    operations = {
        "add": lambda a, b: a + b,
        "sub": lambda a, b: a - b,
        "mul": lambda a, b: a * b,
        "div": lambda a, b: a / b,
        "pow": lambda a, b: a ** b,
        "root": lambda a, b: math.sqrt(a)
    }

    choice = input("Оберіть операцію (add, sub, mul, div, pow, root): ")

    if choice not in operations:
        print("Такої операції не існує!")
        return

    try:
        a = float(input("Введіть перше число: "))
        b = float(input("Введіть друге число: "))
    except ValueError:
        print("Потрібно вводити тільки цифри!")
        return

    if choice == "div" and b == 0:
        print("Ділення на 0 неможливе!")
        return

    result = operations[choice](a, b)
    print("Результат:", result)


calculator()
