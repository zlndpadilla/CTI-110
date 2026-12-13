# Zealand Padilla
# 11/1/2026
# P4HW1
# This program asks the user how many scores they want to enter, then uses a
# loop to collect each score. Each score is checked to make sure it is between
# 0 and 100. After all scores are entered, the program displays the lowest
# score, the score list with the lowest score dropped, the average of the
# remaining scores, and the letter grade for that average.

# Ask the user how many scores they want to enter
num_scores = int(input("How many scores do you want to enter? "))

# While the number is less than 2, tell the user at least 2 scores are needed
# (since the lowest one is dropped) and ask again
while num_scores < 2:
    print("You must enter at least 2 scores, since the lowest score is dropped.")
    num_scores = int(input("How many scores do you want to enter? "))

# Create an empty list to hold all valid test scores
test_scores = []

# For each score number from 1 to the number of scores the user wants:
for count in range(1, num_scores + 1):
    # Ask the user to enter the score
    score = float(input(f"Enter score #{count}: "))

    # While the score is less than 0 or greater than 100,
    # tell the user it is invalid and ask for a valid score
    while score < 0 or score > 100:
        print("INVALID Score entered!!!!")
        print("Score should be between 0 and 100")
        score = float(input(f"Enter score #{count} again: "))

    # The score is valid, so add it to the list
    test_scores.append(score)

# Find the lowest score: start with the first score, then compare each score
# in the list and keep whichever one is smaller
lowest_score = test_scores[0]
for score in test_scores:
    if score < lowest_score:
        lowest_score = score

# Drop the lowest score: find its index, then build a new list
# that includes every score except the one at that index
lowest_index = test_scores.index(lowest_score)
modified_scores = []
for index in range(len(test_scores)):
    if index != lowest_index:
        modified_scores.append(test_scores[index])

# Start a running total at 0, then add each score in the modified list
total = 0
for score in modified_scores:
    total += score

# Calculate the average by dividing the total by the number of scores
average = total / len(modified_scores)

# Determine the letter grade based on the average
if average >= 90:
    letter_grade = 'A'
elif average >= 80:
    letter_grade = 'B'
elif average >= 70:
    letter_grade = 'C'
elif average >= 60:
    letter_grade = 'D'
else:
    letter_grade = 'F'

# Display the lowest score, the modified list, the average and the letter grade
print("------------Results------------")
print(f"{'Lowest Score':<20}: {lowest_score}")
print(f"{'Modified List':<20}: {modified_scores}")
print(f"{'Scores Average':<20}: {average:.2f}")
print(f"{'Grade':<20}: {letter_grade}")
print("-" * 31)
