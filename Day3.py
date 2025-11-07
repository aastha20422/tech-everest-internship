#1. Reverse a string 
Text = input("Enter a string: ")
reverse = Text[::-1]
print("Reversed string:", reverse)


# 2. Vowel Counter

text = input("Enter a word or sentence: ")
vowels = "aeiouAEIOU"
count = 0

for ch in text:
    if ch in vowels:
        count += 1

print("Number of vowels:", count)

#3. using f-strings 
name = input("Enter your name: ")
age = input("Enter your age: ")

print(f"Hello {name}! I am {age} years old.")

