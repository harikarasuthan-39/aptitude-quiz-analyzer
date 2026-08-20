print("APTITUDE QUIZ")

name = input("Enter your name: ")
score = 0

print("\nHi", name)
print("Let's start the quiz!\n")

# Q1
print("1. What is 25% of 200?")
print("A. 25")
print("B. 50")
print("C. 75")
print("D. 100")

answer = input("Enter your answer: ")

if answer.lower() == "b":
    print("Correct!")
    score = score + 1
else:
    print("Wrong! Correct answer is B")
# Q2
print("\n2. What is 15 + 25?")
print("A. 30")
print("B. 35")
print("C. 40")
print("D. 45")

answer = input("Enter your answer: ")

if answer.lower() == "c":
    print("Correct!")
    score = score + 1
else:
    print("Wrong! Correct answer is C")

# Q3
print("\n3. What is 10 x 5?")
print("A. 40")
print("B. 50")
print("C. 60")
print("D. 70")

answer = input("Enter your answer: ")

if answer.lower() == "b":
    print("Correct!")
    score = score + 1
else:
    print("Wrong! Correct answer is B")
# Q4
print("\n4. Find the next number: 2, 4, 6, 8, ?")
print("A. 9")
print("B. 10")
print("C. 11")
print("D. 12")

answer = input("Enter your answer: ")

if answer.lower() == "b":
    print("Correct!")
    score = score + 1
else:
    print("Wrong! Correct answer is B")
# Q5
print("\n5. What is 100 / 4?")
print("A. 20")
print("B. 25")
print("C. 30")
print("D. 40")

answer = input("Enter your answer: ")

if answer.lower() == "b":
    print("Correct!")
    score = score + 1
else:
    print("Wrong! Correct answer is B")

print("          QUIZ RESULT")

print("Name  :", name)
print("Score :", score, "/ 5")

percentage = score * 20

print("Percentage :", percentage, "%")

if score >= 4:
    print("Performance: Excellent!")
elif score >= 3:
    print("Performance: Good!")
elif score >= 2:
    print("Performance: Average")
else:
    print("Performance: Need Improvement")
