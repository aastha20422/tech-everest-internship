#1. Handle division by zero
try:
    a = int(input("Enter numerator: "))
    b = int(input("Enter denominator: "))
    result = a / b
    print("Result:", result)
    #If the denominator is 0 then it will go to except block
except ZeroDivisionError:
    print("Cannot divide by zero!")

#2. Try reading a file that may not exist.
try:
    with open("myfile.txt", "r") as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print("The file does not exist!")

