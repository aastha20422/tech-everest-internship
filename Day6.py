#1. Number is even/odd
def even_odd(num):
    if num % 2 ==0:
        print(num,"is even")
    else:
        print(num,"is odd")

number = int(input("Enter a number:")) #asking user to input a number
even_odd(number)

#2. Factorial of num
def factorial(n):
    fact = 1
    for i in range(1, n + 1):
        fact = fact * i
    return fact

# Ask user for input
num = int(input("Enter a number: "))
print("The factorial of", num, "is", factorial(num))



    