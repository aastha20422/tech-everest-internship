#1. Fibonacci with num
def fibonacci(n):
    if n <= 1:
        return n
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

num = int(input("Enter number: "))

print("Fibonacci sequence:")
for i in range(num):
    print(fibonacci(i), end=" ")

#2. Use *args to sum unlimited numbers 
def add_all(*numbers):
    return sum(numbers)

print("\n" +"Sum =", add_all(2, 4, 6, 8, 10))




