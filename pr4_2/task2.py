def make_multiplier(n):

    def multiply(x):
        return x * n

    return multiply


times3 = make_multiplier(3)
times10 = make_multiplier(10)

print(times3(5))   # 15
print(times10(5))  # 50
