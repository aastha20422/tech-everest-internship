import random

# Generate a random number between 1 and 20
number = random.randint(1, 20)

print("Guess the number between 1 and 20")

# Give the user 5 attempts
for i in range(5):
    guess = int(input("Enter your guess: "))
    
    if guess == number:
        print("Congratulations! You guessed it right!")
        break
    elif guess < number:
        print("Too low!")
    else:
        print("Too high!")
else:
    print("Sorry! The number was", number)


#2. Build a basic contact with dict
contacts = {}  # store contacts

while True:
    print("\n1. Add Contact")
    print("2. View Contacts")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter name: ")
        number = input("Enter number: ")
        contacts[name] = number
        print("Contact added")

    elif choice == "2":
        print("\nContacts:")
        for name, number in contacts.items():
            print(name, ":", number)

    elif choice == "3":
        print("Bye")
        break

    else:
        print("Invalid choice.")
