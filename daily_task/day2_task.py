#Reverse a string
word = "nuba"
print(word[::-1])

# Finding a largest of 3 number
a,b,c = (20, 30, 40)
if a >= b and a >= c:
    largest = a
elif b >= c:
    largest = b
else:
    largest = c
    print("largest number is:", largest)

# count vowels in string
text = "Nuba is learning a python:"
vowel = "aeiouAEIOU"
count = 0
for ch in text:
    if ch in vowel:
        count += 1
print("Number of vowel is:", count)


#  Create a list of squares from 1–10
square = []
for i in range(1, 11):
    square.append(i**2)
print("The square of (1,10)is:", square)


# Build a student record system using dictionary (name, age, marks)

students = {}
students[1] = {"name" : "Nuba", "age": 22, "marks": 59}
students[2] = {"name" : "Nituu", "age": 24, "marks": 79}
students[3] = {"name" : "aliza", "age": 23, "marks": 89}

# display students all record
print("\nAll students record:")
for roll_no, info in students.items():
    print(f"RollNo: {roll_no}, Name: {info["name"]}, Age: {info["age"]}, Marks: {info["marks"]}")

# display record
roll_no = 1
print("\nshow students record :", roll_no)
if roll_no in students:
    print("student record found:", students[roll_no])
else:
    print("student record not found")

# delete record
roll_no = 3
print("\ndelete student record:", roll_no)
if roll_no in students:
    students.pop(roll_no)
    print("Record deleted successfully!!")
else:
    print("Record not found")

# display updated record
print("\nupdated students record:")
for roll_no, info in students.items():
    print(f"RollNo: {roll_no}, Name: {info["name"]}, Age: {info["age"]}, Marks: {info["marks"]}")

# Function to check if a number is prime
def is_prime(num):
    if num <= 1:
        return "Not Prime"
    for i in range(2, num):
        if num % i == 0:
            return "Not Prime" 
    return "Prime"
# Test Function
print(is_prime(2))
print(is_prime(10))
print(is_prime(17))

#ATM simulation (deposit, withdraw, balance using functions
balance = 0
def check_balance():
    print(f"Your current balance is {balance}")
    
def deposit(amount):
    global balance   
    if amount > 0:
        balance += amount
        print(f"{amount} is deposited successfully.")
        print(f"Now your current balance is {balance}")
    else:
        print("Invalid amount deposit")

def withdraw(amount):
    global balance   
    if amount <= 0:
        print("Invalid value")
    elif amount > balance:
        print("Entered amount is greater than available balance")
    else:
        balance -= amount
        print(f"{amount} is withdrawn successfully!!")
        print(f"Available balance is {balance}")
   
while True:
    print("\nATM menu")
    print("1. Check balance")
    print("2. Deposit balance")
    print("3. Withdraw balance")
    print("4. Exit")
    
    choice = input("Enter your choice: ")
    
    if choice == '1':
        check_balance()
    elif choice == '2':
        amt = int(input("Enter amount to deposit: "))
        deposit(amt)
    elif choice == '3':
        amt = int(input("Enter amount to withdraw: "))
        withdraw(amt)
    elif choice == '4':
        print("Thank you for using ATM")
        break
    else:
        print("Invalid choice")


# Contact book (add, search, delete contacts using dictionary)

contacts = {}
def add_contact(name, number):
    contacts[name] = number
    print(f" your contact added successfully!")
def view_contact():
    if contacts:
        print("--\ncontact list--")
        for name, number in contacts.items():
            print(f"{name}: {number}")
    else:
        print("no contact found")
def search_contact(name):
    if name in contacts:
        print(f"found: {name}: {contacts[name]}")
    else:
        print(f"contact{name} not found")
def delete_contact():
    if name in contacts:
        print(f"contact {name} deleted successfully")
    else:
        print(f"contact {name} not found")

while True:
    print("\n1. add contact")
    print("2. view Contact")
    print("3. search contact")
    print("4. delete contact")
    print("5. Exit")
    choice = input("\nPlease Nuba Enter your choice:")
    if choice == "1":
      name = input("Enter name:")
      number = input("Enter number:")
      add_contact(name, number)
    elif choice == "2":
       view_contact()
    elif choice == "3":
       name = input("Enter name to search:")
       search_contact(name)
    elif choice == "4":
        name = input("Enter name to delete:")
        delete_contact()
    elif choice == "5":
        print("Thank you, goodbye")
        break
    else:
        print("Invalid choice")