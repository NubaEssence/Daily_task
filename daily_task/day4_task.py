# Write a program to append text to a file
f = open("C:\\Users\\Admin\\Documents\\demo.txt.txt", "a")
f.write("\ncurrently i am learning python")
f.close()

# Read contents of a file and print them
f = open("C:\\Users\\Admin\\Documents\\demo.txt.txt", "r")
print(f.read())
f.close()

# Use math to calculate factorial of a number
import math
print(math.factorial(5))

# Use random to generate a random number between 1–10
import random
print(random.randint(1,10))

# Expense Tracker (Beginner version) → Add expenses, view total, save to file

while True:
    print("\n1. Add expense")
    print("2. View expense")
    print("3. Exit") 
    choice =int(input("Please Enter your choice(1/2/3):"))

    if choice==1:
      month = input("Enter month:")
      groceries = float(input("Enter groceries ecpense:"))
      rent = float(input("Enter rent expense:"))
      electricity = float(input("Enter electricity bill:"))
      water = float(input("Enter water bill:"))
      total = groceries+rent+electricity+water
      with open("C:\\Users\\Admin\\Documents\\Expense.txt", "a") as f:
        f.write(f"\nMonth: {month}, \nRent: {rent}, \nElectricity: {electricity}, \nWater: {water}, \nTotal: {total}")
        print("\nTotal monthely expense is:", total)
        print("\nExpense for", month, "saved successfully")
    elif choice==2:
        x= open("C:\\Users\\Admin\\Documents\\Expense.txt","r")
        print(x.read())
    elif choice==3:
        
       print("Thanks for using bye")
       break
    else:
       print("Invalid choice")


 # Quiz Game → Ask questions, count score, save results in a file
while True:
    print("\n1. Quiz Game")
    print("2. View Score")
    print("3. Play again")
    print("4. Exit")

    choice = input("Enter your choice (1/2/3): ")

    if choice == "1":
        Score = 0
        print("----- Hello, welcome to the Quiz game -----\n")
        print("Answer the following questions:\n")
        name = input("Whats your name:")
        q1 = input("Q1. What is the capital of India? ")
        if q1.lower() == "delhi":
            print("Correct hai")
            Score += 1
        else:
            print("Wrong! The correct answer is Delhi.\n")

        q2 = input("Q2. Who is known as the father of physics? ")
        if q2.lower() == "newton":
            print("Correct hai")
            Score += 1
        else:
            print("Wrong! The correct answer is Newton.\n")

        q3 = input("Q3. Which planet is known as the red planet? ")
        if q3.lower() == "mars":
            print("Correct hai")
            Score += 1
        else:
            print("Wrong! The correct answer is Mars.\n")

        print(f"your final score is: {Score}/3\n")


        with open("C:\\Users\\Admin\\Documents\\quiz_result.txt", "a") as f:
            f.write(f"\nPlayer name: {name}, Score: {Score}/3")

    elif choice == "2":

            with open("C:\\Users\\Admin\\Documents\\quiz_result.txt", "r") as f:
                print("\n--- Previous Scores ---")
                print(f.read())


    elif choice == "3":
        play_again = input("Do you want to play again? (yes/no): ")
        if play_again.lower() != "yes":
            print("Thanks for playing") 

    elif choice == "4":
        print("Now get lost")
    else:                                                  
        print("Invalid choice")
    