score = 0

print("Simple Quiz!")
print("-------------")

# Question 1
answer = input("1. What is the capital of France? ")
if answer.lower() == "paris":
    print("Correct!")
    score += 1
else:
    print("Wrong!")

# Question 2
answer = input("2. How many days are in a week? ")
if answer == "7":
    print("Correct!")
    score += 1
else:
    print("Wrong!")

# Question 3
answer = input("3. What is 5 + 3? ")
if answer == "8":
    print("Correct!")
    score += 1
else:
    print("Wrong!")

print("\nQuiz finished!")
print("Your score:", score, "/ 3")
