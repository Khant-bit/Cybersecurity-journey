# This is a basic Python calculator.
print("This is a one-of-a-kind calculator.")
first_number = float(input("Enter the first number: "))
operation = input("Pick an operation (+, -, /, *): ")
second_number = float(input("Enter the second number: "))

if operation == "+":
    result = first_number + second_number
elif operation == "-":
    result = first_number - second_number
elif operation == "*":
    result = first_number * second_number
elif operation == "/":
    if second_number == 0:
        print("Cannot divide by zero.")
        raise SystemExit
    result = first_number / second_number
else:
    print("Invalid operation.")
    raise SystemExit

print(f"The result is: {result}")