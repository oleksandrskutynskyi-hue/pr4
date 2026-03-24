def action_counter(username):

    count = 0  # змінна у замиканні

    def inner_action():
        nonlocal count
        count += 1
        print(f"{username} виконав дію №{count}")

    return inner_action


# два незалежні лічильники
ivan_counter = action_counter("Ivan")
petro_counter = action_counter("Petro")

ivan_counter()
ivan_counter()
petro_counter()
petro_counter()
ivan_counter()
