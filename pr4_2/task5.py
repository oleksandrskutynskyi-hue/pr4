def require_role(role):

    def decorator(func):

        def wrapper(user_role, *args, **kwargs):

            if user_role != role:
                raise PermissionError("Доступ заборонено! Неправильна роль!")

            return func(*args, **kwargs)

        return wrapper

    return decorator


@require_role("admin")
def secret_function():
    print("Вітаю! Ви адмін і маєте доступ 😄")


# перевірка
secret_function("admin")

# якщо запустити так — буде помилка:
# secret_function("user")
