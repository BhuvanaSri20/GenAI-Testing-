a = int(input("enter first number : "))
b = int(input("enter second number : "))
c = input("enter the operation you want to perform : ")
if a > 0 or b > 0:
    if c == "+":
        result = a + b
        print(f"addition of {a} and {b} is {result}")
    elif c == "-":
        result = a - b
        print(f"subtraction of {a} and {b} is {result}")
    elif c == "*":
        result = a * b
        print(f"multiplication of {a} and {b} is {result}")
    elif c == "/":
        result = a / b
        print(f"division of {a} and {b} is {result}")
    else:
        print("Invalid operation")
else:
    print("Please enter positive numbers only")
'''print(f"addition of {a} and {b} is {c}")
print("Difference between ",a," ",b, " is ",a - b) 
print(f"Product of {a} and {b} is ",a * b)'''
