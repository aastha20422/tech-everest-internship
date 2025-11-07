import datetime

# 1️⃣ Save user note with timestamp
def save_note():
    note = input("Enter a note: ")
    with open("notes.txt", "a") as f:
        f.write(f"{datetime.datetime.now()} - {note}\n")
    print("Note saved!\n")

# 2️⃣ Fibonacci using recursion
def fib(n):
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)

# 3️⃣ Global and local variable example
count = 0

def increase():
    global count
    count += 1
    print("Global count:", count)

def local_example():
    word = "I am local"
    print(word)

# 4️⃣ *args and **kwargs examples
def add_all(*nums):
    return sum(nums)

def show_details(**info):
    for k, v in info.items():
        print(f"{k}: {v}")

# 5️⃣ Class and Object example
class Notes:
    def __init__(self, owner):
        self.owner = owner
        self.items = []

    def add(self, text):
        self.items.append(text)
        print("Note added!")

    def show(self):
        print(f"\nNotes of {self.owner}:")
        for n in self.items:
            print("-", n)

# ---------------- MAIN ----------------
print("=== Simple Python Utility ===\n")

save_note()

num = int(input("Enter a number for Fibonacci: "))
print("Fibonacci:", fib(num), "\n")

increase()
local_example()

print("\nSum of numbers:", add_all(2, 4, 6, 8))

print("\nUser Info:")
show_details(name="Aastha", city="Kathmandu")

my = Notes("Aastha")
my.add("Learn Python")
my.add("Practice recursion")
my.show()
