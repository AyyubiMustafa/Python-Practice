# Q - 1. Print numbers from 1 to 10
for i in range(1, 11):
    print(i)



# Q - 2. Print even numbers from 1 to 50
for i in range(1, 51):
    if i % 2 == 0:
        print(i)



# Q - 3. Print odd numbers from 1 to 50
for i in range(1, 51):
    if i % 2 != 0:
        print(i)



# Q - 4. Calculate the sum of numbers from 1 to N
N = int(input("Enter the value of N: "))
total = 0

for i in range(1, N + 1):
    total += i

print("Sum:", total)



# Q - 5. Print the multiplication table of a number
number = int(input("Enter a number: "))

for i in range(1, 11):
    print(number, "x", i, "=", number * i)



# Q - 6. Print numbers from 20 to 1
for i in range(20, 0, -1):
    print(i)



# Q - 7. Count the digits in a number
number = abs(int(input("Enter a number: ")))
count = 0

if number == 0:
    count = 1
else:
    while number > 0:
        number //= 10
        count += 1

print("Number of digits:", count)



# Q - 8. Calculate the factorial of a number
number = int(input("Enter a non-negative number: "))
factorial = 1

if number < 0:
    print("Factorial is not defined for negative numbers.")
else:
    for i in range(1, number + 1):
        factorial *= i
    print("Factorial:", factorial)



# Q - 9. Calculate base raised to exponent without using **
base = int(input("Enter the base: "))
exponent = int(input("Enter a non-negative exponent: "))
result = 1

if exponent < 0:
    print("Please enter a non-negative exponent.")
else:
    for i in range(exponent):
        result *= base
    print("Result:", result)



# Q - 10. Count vowels in a string
text = input("Enter a string: ")
vowels = "aeiouAEIOU"
count = 0

for character in text:
    if character in vowels:
        count += 1

print("Number of vowels:", count)



# Q - 11. Find the maximum value in a list without using max()
numbers = [12, 45, 7, 89, 23]
largest = numbers[0]

for number in numbers:
    if number > largest:
        largest = number

print("Largest value:", largest)



# Q - 12. Print an increasing star pattern
for i in range(1, 6):
    print("*" * i)



# Q - 13. Print a decreasing star pattern
for i in range(5, 0, -1):
    print("*" * i)



# 1. Shopping Cart System
cart = []

while True:
    item = input("Enter item (or 'done' to finish): ")
    if item.lower() == "done":
        break
    cart.append(item)

print("Items in your cart:", cart)



# 2. Student Marks Entry
marks = []

for i in range(5):
    value = int(input(f"Enter marks for student {i + 1} (-1 to stop): "))

    if value == -1:
        break
    if value < 0 or value > 100:
        print("Invalid marks")
        continue

    marks.append(value)

print("Valid Marks:", marks)
if len(marks) > 0:
    average = sum(marks) / len(marks)
    print("Average:", average)
else:
    print("No valid marks entered.")



# 3. Class Attendance Tracker
students = ["Ali", "Sara", "Ahmed", "Ayesha"]
present_list = []

for student in students:
    answer = input(f"Is {student} present (yes/no)? ").lower()

    if answer == "no":
        continue
    if answer == "yes":
        present_list.append(student)

print("Present Students:", present_list)



# 4. Traffic Light System
color = input("Enter light color (red/yellow/green): ").lower()

if color == "red":
    print("Stop! Wait for green light.")
elif color == "yellow":
    print("Get ready to stop.")
elif color == "green":
    print("Go!")
else:
    print("Invalid traffic light color.")



# 5. Hotel Room Booking
available_rooms = [101, 102, 103, 104, 105]
booked_rooms = []

while len(available_rooms) > 0:
    print("Available rooms:", available_rooms)
    room = int(input("Choose a room: "))

    if room not in available_rooms:
        print("Room not available.")
        continue

    available_rooms.remove(room)
    booked_rooms.append(room)
    print("Room", room, "booked successfully!")

print("All rooms are booked.")
print("Booked rooms:", booked_rooms)



# 6. Daily Task Reminder
tasks = []

for i in range(5):
    task = input(f"Enter task {i + 1}: ")
    tasks.append(task)

print("Today's Tasks:", tasks)

completed = input("Enter completed task to remove: ")
if completed in tasks:
    tasks.remove(completed)
else:
    print("Task not found.")

print("Remaining Tasks:", tasks)



# 7. Fast Food Ordering with Stop Option
menu = ["Burger", "Pizza", "Fries", "Drink"]
order = []

for i in range(100):
    item = input("Enter item (or 'stop' to finish): ").title()

    if item.lower() == "stop":
        break
    if item not in menu:
        print("Item not on menu.")
        continue

    order.append(item)

print("Your order:", order)



# 8. ATM Simulation
correct_pin = 1234

for i in range(3):
    pin = int(input("Enter PIN: "))

    if pin == correct_pin:
        print("Access Granted!")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        break
    else:
        print("Wrong PIN. Try again.")
else:
    print("Too many incorrect attempts.")



# 9. Employee List Search
employees = ["Ali", "Sara", "Ahmed", "Ayesha", "Bilal"]
search_name = input("Enter employee name: ").strip().lower()

for employee in employees:
    if employee.lower() == search_name:
        print("Employee found in record.")
        break
else:
    print("Not found.")



# 10. Bank Transaction Log
deposits = []

for i in range(5):
    amount = int(input("Enter deposit amount: "))

    if amount > 10000:
        print("Exceeds limit. Stopping.")
        break
    if amount <= 0:
        print("Invalid amount, skipped.")
        continue

    deposits.append(amount)

print("Valid Deposits:", deposits)
print("Total deposits:", sum(deposits))



# 11. Car Rental System
cars = ["Civic", "Corolla", "City", "Alto"]
booked_cars = []

for i in range(100):
    car = input("Enter car name (or 'stop' to finish): ").strip().title()

    if car.lower() == "stop":
        break
    if car not in cars:
        print("Car not available.")
        continue

    booked_cars.append(car)
    print(car, "booked successfully.")

print("Booked Cars:", booked_cars)



# 12. Discount Offer Program
items = ["Shoes", "Bag", "Watch", "Shirt", "Jeans"]

while True:
    item = input("Enter item (or 'exit' to finish): ").strip().title()

    if item.lower() == "exit":
        print("Program ended.")
        break
    if item not in items:
        print("Item not available.")
        continue

    if item == "Shoes":
        print("50% discount!")
    else:
        print("Added to cart.")



# 13. Course Registration System
courses = ["AI", "Python", "Math", "Physics"]
registered = []

while True:
    course = input("Enter course (or 'exit' to finish): ").strip().title()

    if course.lower() == "exit":
        break
    if course not in courses:
        print("Not available.")
        continue

    registered.append(course)

print("Registered:", registered)



# 14. Electricity Bill Tracker
bills = []

for month in range(1, 13):
    bill = float(input(f"Enter bill for month {month} (0 to stop): "))

    if bill == 0:
        break
    if bill < 0:
        print("Invalid bill amount.")
        continue

    bills.append(bill)

if len(bills) > 0:
    total = sum(bills)
    average = total / len(bills)
    print("Bills:", bills)
    print("Total:", total)
    print("Average:", average)
else:
    print("No bills entered.")



# 15. Menu-Driven Banking System
balance = 0.0

while True:
    print("\n--- Banking Menu ---")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Check Balance")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        print("Account created successfully.")
    elif choice == "2":
        amount = float(input("Enter deposit amount: "))
        if amount > 0:
            balance += amount
            print("Deposit successful.")
        else:
            print("Invalid amount.")
    elif choice == "3":
        amount = float(input("Enter withdrawal amount: "))
        if amount <= 0:
            print("Invalid amount.")
        elif amount > balance:
            print("Insufficient balance.")
        else:
            balance -= amount
            print("Withdrawal successful.")
    elif choice == "4":
        print("Current balance:", balance)
    elif choice == "5":
        print("Thank you for using the banking system.")
        break
    else:
        print("Invalid option. Try again.")



# 16. Print a number pattern
for i in range(1, 6):
    for j in range(1, i + 1):
        print(j, end="")
    print()



# 17. School Marks Report
student_totals = []

for student in range(1, 4):
    print(f"Enter marks for Student {student}:")
    total = 0

    for subject in range(1, 4):
        marks = float(input(f"Subject {subject}: "))
        total += marks

    student_totals.append(total)
    print("Total:", total, "Average:", total / 3)

print("All student totals:", student_totals)
print("Class average total:", sum(student_totals) / len(student_totals))



# 18. Quiz Game
questions = [
    ("What is the capital of Pakistan? ", "islamabad"),
    ("Which language are we learning? ", "python"),
    ("How many days are in a week? ", "7")
]
score = 0

for question, answer in questions:
    user_answer = input(question).strip().lower()

    if user_answer == answer:
        print("Correct!")
        score += 1
    else:
        print("Incorrect. Correct answer:", answer)

print("Your score:", score, "out of", len(questions))



# 19. Shop Sales Tracker
daily_totals = []

for day in range(1, 6):
    print(f"Day {day}:")
    daily_total = 0

    for product in range(1, 4):
        sale = float(input(f"Product {product} sale: "))

        if sale == 0:
            print("Sale skipped.")
            continue
        if sale < 0:
            print("Invalid sale, skipped.")
            continue

        daily_total += sale

    daily_totals.append(daily_total)

print("Daily Totals:", daily_totals)
print("Grand Total:", sum(daily_totals))



# 20. Student Attendance Tracker
attendance = []

for class_number in range(1, 3):
    print(f"Class {class_number}:")
    class_attendance = []

    for student in range(1, 4):
        status = input(f"Student {student} (P/A): ").strip().upper()

        while status not in ["P", "A"]:
            print("Please enter P or A.")
            status = input(f"Student {student} (P/A): ").strip().upper()

        class_attendance.append(status)

    attendance.append(class_attendance)

print("Attendance Chart:", attendance)



# 21. Cinema Seat Booking System
seating_chart = []

for row in range(1, 4):
    print(f"Row {row}:")
    seats = []

    for seat in range(1, 6):
        answer = input(f"Seat {seat} booked? (Y/N): ").strip().upper()

        while answer not in ["Y", "N"]:
            print("Please enter Y or N.")
            answer = input(f"Seat {seat} booked? (Y/N): ").strip().upper()

        if answer == "Y":
            seats.append("Booked")
        else:
            seats.append("Available")

    seating_chart.append(seats)

print("Seating Chart:")
for row in seating_chart:
    print(row)



# 22. Multiplication Table Generator (skip 4)
for number in range(2, 6):
    if number == 4:
        continue

    print("\nTable of", number)
    for multiplier in range(1, 11):
        print(number, "x", multiplier, "=", number * multiplier)



# 23. Hotel Room Booking Tracker
for floor in range(1, 4):
    booked = 0
    available = 0
    print(f"Floor {floor}:")

    for room in range(1, 5):
        answer = input(f"Room {room} booked? (Y/N): ").strip().upper()

        while answer not in ["Y", "N"]:
            print("Please enter Y or N.")
            answer = input(f"Room {room} booked? (Y/N): ").strip().upper()

        if answer == "Y":
            booked += 1
        else:
            available += 1

    print(f"Floor {floor}: {booked} booked, {available} available")



# 24. Invoice Tax Calculator
invoice_totals = []

for invoice in range(1, 4):
    print(f"Invoice {invoice}:")
    subtotal = 0

    for item in range(1, 5):
        price = float(input(f"Enter price of item {item}: "))
        subtotal += price

    tax = subtotal * 0.10
    total = subtotal + tax
    invoice_totals.append(total)

    print("Subtotal:", subtotal)
    print("10% tax:", tax)
    print("Invoice total:", total)

print("All invoice totals:", invoice_totals)



# 25. Student Result Sheet
for student in range(1, 6):
    print(f"\nStudent {student}:")
    marks_list = []
    total = 0
    failed = False

    for subject in range(1, 5):
        marks = float(input(f"Subject {subject} marks: "))
        marks_list.append(marks)
        total += marks

        if marks < 33:
            print(f"Failed in Subject {subject}")
            failed = True

    average = total / 4

    if failed:
        grade = "F"
    elif average >= 80:
        grade = "A"
    elif average >= 70:
        grade = "B"
    elif average >= 60:
        grade = "C"
    elif average >= 50:
        grade = "D"
    else:
        grade = "F"

    print("Marks:", marks_list)
    print("Total:", total)
    print("Average:", average)
    print("Grade:", grade)



# 26. Holiday Package Evaluator
for package in range(1, 4):
    print(f"\nPackage {package}:")
    ratings = []

    for feature in range(1, 4):
        rating = float(input(f"Enter rating for feature {feature} (0-5): "))

        if rating == 0:
            print("Rating skipped.")
            continue
        if rating < 0 or rating > 5:
            print("Invalid rating, skipped.")
            continue

        ratings.append(rating)

    if len(ratings) > 0:
        average = sum(ratings) / len(ratings)
        print("Ratings:", ratings)
        print("Average rating:", round(average, 2))
    else:
        print("No valid ratings entered.")

