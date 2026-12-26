# simple-calculator
my second python project
# Simple Calculator

a = float(input("First number enter chey: "))
b = float(input("Second number enter chey: "))
op = input("Operator enter chey (+, -, *, /): ")

if op == "+":
    print("Result:", a + b)
elif op == "-":
    print("Result:", a - b)
elif op == "*":
    print("Result:", a * b)
elif op == "/":
    print("Result:", a / b)
else:
    print("Wrong operator bro!")
