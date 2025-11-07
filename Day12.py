# Open a file in append mode using 'with'
with open("aboutme.txt", "a") as file:
    # Take input from the user
    user_input = input("Enter something: ")

    # Write the input into the file
    file.write(user_input + "\n")

print("Your input has been saved to aboutme.txt")

#2
# Open file in read mode using 'with'
with open("aboutme.txt", "r") as file:
    # Read all lines
    lines = file.readlines()

    # Print the total number of lines
    print("Number of lines in file:", len(lines))

