# Calculate sum, mul, exp of given a, b
# Use sys.argv to read operation type, read 2 numeric args, call correct function and print results

import sys

def sum(a, b):
    return a + b            

def mul(a, b):
    return a * b    

def exp(a, b):
    return a ** b

if __name__ == "__main__":
    # graceful exit here if the user didnt meet requirement for prompting
    if len(sys.argv) != 4:
        print("Usage: python Practice.py <operation> <num1> <num2>")
        sys.exit(1)

    operation = sys.argv[1]
    try:
        num1 = float(sys.argv[2])
        num2 = float(sys.argv[3])
    except ValueError:
        print("Please provide valid numeric arguments.")
        sys.exit(1)

    if operation == "A":
        result = sum(num1, num2)
    elif operation == "B":
        result = mul(num1, num2)
    elif operation == "C":
        result = exp(num1, num2)
    else:
        print("Invalid operation. Use 'A', 'B', or 'C'.")
        sys.exit(1)

    print(f"The result of {operation}({num1}, {num2}) is: {result}")