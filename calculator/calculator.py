# Pure Python Calculator using Dictionaries, Sets, and Operators

n1 = float(input("Enter first number: "))
op = input("Choose operator (+, -, *, /, **, %): ").strip()
n2 = float(input("Enter second number: "))

valid_operators = {"+", "-", "*", "/", "**", "%"}
division_operators = {"/", "%"}

if op not in valid_operators:
    print("Error: Invalid operator selected.")
elif op in division_operators and n2 == 0:
    print("Error: Cannot divide by zero.")
else:
    safe_n2 = 1 if (op in division_operators and n2 == 0) else n2
    
    calc_dict = {
        "+": n1 + n2,
        "-": n1 - n2,
        "*": n1 * n2,
        "/": n1 / safe_n2,
        "**": n1 ** n2,
        "%": n1 % safe_n2
    }
    
    result = calc_dict[op]
    print(f"Result: {n1} {op} {n2} = {result}")
