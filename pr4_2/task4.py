import time

numbers = [4, 45, -3, 12, 23, 34, 54, 90, 23, 34, 100, 45, -78, 23, 1]


def time_decorator(func):

    def wrapper():
        start = time.time()
        result = func()
        end = time.time()
        print(f"{func.__name__} виконувався {round(end - start, 6)} секунд")
        return result

    return wrapper


@time_decorator
def power_for():
    result = []
    for num in numbers:
        result.append(num ** 10)
    return result


@time_decorator
def power_while():
    result = []
    i = 0
    while i < len(numbers):
        result.append(numbers[i] ** 10)
        i += 1
    return result


@time_decorator
def power_lambda():
    return list(map(lambda x: x ** 10, numbers))


print(power_for())
print(power_while())
print(power_lambda())
