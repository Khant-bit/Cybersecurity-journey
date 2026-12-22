# This  is a basic python calculator
print(f"Calculator")
n1 = float(input("First number:"))
op = input("operator(+,-,*,/):")
n2 = float(input("Second number:"))
if op == "+":
    print(n1+n2)
elif op == "-":
    print(n1-n2) 
elif op == "*":
    print(n1*n2)
elif op == "/":
    if n2 != 0:
        print(n1/n2)
    else:
        print("Syntax error")
        