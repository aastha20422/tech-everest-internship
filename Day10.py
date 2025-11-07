# Step 1: Create a dictionary of questions and answers
quiz = {
    "What is the capital of Nepal? ": "Kathmandu",
    "Which programming language is this quiz written in? ": "Python",
    "What is 5 + 3? ": "8",
    "Which planet is known as the Red Planet? ": "Mars"
}

# Step 2: Initialize score
score = 0

# Step 3: Ask each question
for question, answer in quiz.items():
    user_answer = input(question)
    if user_answer.strip().capitalize() == answer.capitalize():
        print("Correct!")
        score += 1
    else:
        print(" Wrong! The correct answer is:", answer)
    print()  # blank line for readability

# Step 4: Show final score
print("Your final score is:", score, "out of", len(quiz))
