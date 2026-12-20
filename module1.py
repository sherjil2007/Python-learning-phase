def add_numbers(a, b):
    add = a + b
    return add

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

result = add_numbers(a, b)

print(f"{a} + {b} = {result}")
print("The result is:", result)