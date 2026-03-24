def logger_decorator(func):

    def wrapper(*args, **kwargs):
        print("Функція:", func.__name__)
        print("Аргументи:", args)
        print("Іменовані аргументи:", kwargs)
        return func(*args, **kwargs)

    return wrapper


@logger_decorator
def user_info(name, age, gender, city, hobby, job):
    print(name, age, gender, city, hobby, job)


user_info("Ivan", 20, "Male", "Kyiv", "Football", "Student")
