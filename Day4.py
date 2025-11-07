# 1. Create a to-do list 
# Step 1: Create an empty list
todo_list = []

# Step 2: Ask user to add tasks
task = input("Enter a task: ")
todo_list.append(task)  # add task to the list

task = input("Enter another task: ")
todo_list.append(task)  # add another task

# Step 3: Show the To-Do List
print("To-Do List:")
print(todo_list)

#2. Return max, min and avg
# Take numbers from user
numbers = input("Enter numbers separated by space: ")
numbers_list = [float(num) for num in numbers.split()]  # convert to list of numbers

# Find max, min, average
maximum = max(numbers_list)
minimum = min(numbers_list)
average = sum(numbers_list) / len(numbers_list)

# Show results
print("Maximum:", maximum)
print("Minimum:", minimum)
print("Average:", average)
