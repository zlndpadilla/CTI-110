# Zealand Padilla
# 11/1/2026
# P4LAB2
# This program asks the user for an integer. If the number is 0 or greater,
# it displays the multiplication table for that number from 1 to 12. If the
# number is negative, it tells the user negative values are not accepted.
# The user can choose to run the program again or end it.

'''
Pseudocode:

1. Set run_again to "yes" so the loop starts
2. WHILE run_again is not "no":
    a. INPUT: Ask the user to enter an integer and store it in user_num
    b. DECISION: Check if user_num is 0 or greater
        - IF user_num >= 0:
            * FOR each number item from 1 to 12:
                - Multiply user_num by item
                - Display "user_num * item = result"
        - ELSE (user_num is less than 0):
            * Display a message that negative values are not accepted
    c. REPEAT: Ask the user if they want to run the program again
       and store the answer in run_again
3. EXIT: When the user enters "no", the while loop ends
4. Display "Program is ending...."
'''

run_again = 'yes'

# while loop controls whether the program repeats
while run_again != "no":

    user_num = int(input("Enter an integer: "))

    if user_num >= 0:
        # for loop prints the times table for this number, from 1 through 12
        for item in range(1, 13):
            print(f"{user_num} * {item} = {user_num * item}")
    else:
        print("Negative values are not accepted.")

    run_again = input("Would you like to run the program again? ")

# The user typed 'no', so the loop ends here
print("Program is ending....")
