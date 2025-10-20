#Create a class Car with attributes brand and year
class Car:
    def __init__(self, brand, year):
        self.brand = brand
        self.year = year

car1 = Car("Honda", 2020)
car2 = Car("Toyota", 2022)
car3 = Car("Tata", 2023)
car4 = Car("BMW", 2019)

print(f"Car1: {car1.brand}, Year: {car1.year}")
print(f"Car2: {car2.brand}, Year: {car2.year}")
print(f"car3: {car3.brand}, Year: {car3.year}")
print(f"car4: {car4.brand}, Year: {car4.year}")

#Create a class Circle with methods for area & perimeter
import math
class Circle:
    def __init__(self, radius):
        self.radius = radius
    
    def area(self):
        return math.pi * (self.radius**2)
    
    def perimeter(self):
        return 2*math.pi*self.radius
    
c1 = Circle(15)
print("Radius:", c1.radius)
print("Area:", c1.area())
print("Perimeter:", c1.perimeter())

# write a try-except block to handle division by zero
try:
    a = int(input("Enter numerator: "))
    b = int(input("Enter denominator: "))
    result = a / b
    print("Result:", result)

except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")

# Class BankAccount with deposit, withdraw, balance methods
class Bankaccount:
    def __init__(self, balance=0):
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"\n{amount} has been deposited successfully!")
        else:
            print("Invalid deposit amount")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdraw amount")
        elif amount > self.balance:
            print("Insufficient balance")
        self.balance -= amount
        print(f"\n{amount} has been withdrawn successfully!")
        print(f"Updated balance: {self.balance}")

    def check_balance(self):
        print(f"\nYour current balance is {self.balance}")


# Extended class
class SavingsAccount(Bankaccount):
    def __init__(self, balance=0, interest_rate=0.05):  
        super().__init__(balance)
        self.interest_rate = interest_rate

    def calculate_interest(self):
        interest = self.balance * self.interest_rate
        print(f"\nInterest earned: {interest}")
        return interest
    
acc1 = SavingsAccount(1000)  # object of SavingsAccount
acc1.check_balance()
acc1.deposit(2000)
acc1.check_balance()
acc1.withdraw(1000)
acc1.check_balance()
acc1.calculate_interest()

# Student grade manager (take marks, calculate grade, store in dictionary)
students = {
    "Nuba": 87,
    "Nitoo": 98,
    "Aliza": 79
}

def calculate_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 80:
        return "B"
    elif marks >= 70:
        return "C"
    elif marks >= 60:
        return "D"
    else:
        return "F"

while True:
    print("\n--- Student Grade Manager ---")
    print("1. Add Student")
    print("2. View Records")
    print("3. Exit")
    
    choice = input("Enter your choice (1/2): ")

    if choice == "1":  
        name = input("Enter student name: ")
        marks = int(input("Enter marks:"))
        students[name] = marks
        print(f" Record added for {name}")

    elif choice == "2":  
        if not students:
            print(" No records found!")
        else:
            print("\n--- Student Records ---")
            for name, marks in students.items():
                grade = calculate_grade(marks)   
                print(f"Name: {name}, Marks: {marks}, Grade: {grade}")
   
    elif choice == "3":
        print("Thank you for using") 
        break

    else:
        print("Invalid choice")