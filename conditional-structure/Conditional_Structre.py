#                   ----------------------------- If Condition Question -----------------------------

# 1. Write a Python program to check if a number is positive, negative or zero.
check_number = int(input("Enter a number: "))
if check_number > 0:
    print("The number is positive.")
elif check_number < 0:
    print("The number is negative.")
else:
    print("The number is zero.")

# 2. Write a Python program to check if a number is even or odd.
check_even_odd = int(input("Enter a number: "))
if  check_even_odd % 2 == 0:
    print("The number is even.")
else: 
    print("The number is odd.")

# 3. ask the user to enter their age and check if they are eligible to vote (age >= 18).
age = int(input("Enter your age: "))
if age >= 18:
    print("You are eligible to vote.") 
else:
    print("You are not eligible to vote.")

# 4. take tow numbers from the user and check which one is greater. if equal, print that they are equal.
num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))
if num1 > num2:
    print(f"{num1} is greater than {num2}.")
elif num1 < num2:
    print(f"{num2} is greater than {num1}.")
else:
    print(f"{num1} and {num2} are equal.")

# 5. ask the user to enter their marks and check if they have passed or failed (pass mark is 40).
marks = int(input("Enter your marks: "))
if marks >= 40:
    print("You have passed.")  
else:
    print("You have failed.")

# 6. ask the user to enter their marks and grade them based on the following criteria:
marks = int(input("Enter your marks: "))
if marks >= 90:
    print("Grade: A")
elif marks >= 80:
    print("Grade: B")
elif marks >= 70:
    print("Grade: C")
elif marks >= 60:
    print("Grade: D")
elif marks >= 50:
    print("Grade: E")
else:
    print("Grade: F")

# 7. ask the user to enter year and check if it is a leap year or not.
year = int(input("Enter a year: "))
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(f"{year} is a leap year.")
else:
    print(f"{year} is not a leap year.")

# 8. ask the user to enter password if password is @AMMAK print "Access granted" else print "Access denied".
password = input("Enter the password: ")
if password == "@AMMAK":
    print("Access granted.")
else:   
    print("Access denied.")

# 9. ask the user for temperature in Celsius and check if it is hot (>=30), warm (20-29), or cold (<20).
temperature = float(input("Enter the temperature in Celsius: "))
if temperature >= 30:
    print("It is hot.")
elif 20 <= temperature < 30:
    print("It is warm.")
else:
    print("It is cold.")

# 10. ask marks from the user if make = 100 print Excellent, if marks >= 80 print Very Good, if marks >= 60 print Good, if marks >= 40 print Pass, else print Fail.
marks = int(input("Enter your marks (out of 100): "))   
if marks == 100:
    print("Excellent")
elif marks >= 80:
    print("Very Good")
elif marks >= 60:
    print("Good")
elif marks >= 40:
    print("Pass")
else:
    print("Fail")

# 11. ask the user to enter two numbers and if operation is +, print the sum, if operation is -, print the difference, if operation is *, print the product, if operation is /, print the quotient, else print "Invalid operation".
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
operation = input("Enter the operation (+, -, *, /): ")
if operation == "+":
    print(f"The sum is: {num1 + num2}")
elif operation == "-":
    print(f"The difference is: {num1 - num2}") 
elif operation == "*":
    print(f"The product is: {num1 * num2}")
elif operation == "/":
    if num2 != 0:
        print(f"The quotient is: {num1 / num2}")
    else:
        print("Error: Division by zero is not allowed.")    
else:
    print("Invalid operation.")


# 12. Write a program that prompts the user to input a number from 1 to 7. and display the corresponding day of the week (1 for Monday, 2 for Tuesday, etc.). If the input is not in the range, print "Invalid input".
day = int(input("Enter any number between 1 to 7"))
if day == 1 :
    print("Sunday")
elif day == 2 : 
    print("Monday")
elif day == 3 : 
    print("Tuesday")
elif day == 4 :
    print("Wednesday")
elif day == 5 :
    print("Thursday")
elif day == 6 :
    print("Friday")
elif day == 7 :
    print("Saturday")
else :
    print("Invalid input")


# 13. Write a program that prompts the user to enter their weight (in kilograms) and height (in meters). The program should calculate the Body Mass Index (BMI) using the formula: BMI = weight / (height * height).
weight = float(input("Enter your weight in kilograms: "))
height = float(input("Enter your height in meters: "))
weight = weight / (height * height)
if weight < 18.5 : 
    print("Underweight")
elif weight >= 18.5 and weight <= 24.9:
    print("Normal Weight")
elif weight >= 25 and weight <= 29.9 :
    print("Overweight")
elif weight >= 30 :
    print("Obesity")
else :
    print("Invalid input")

# 14.The roots of the quadratic equation ax2+ bx + c = 0, a ≠ 0 are given by the following formula: 
# In this formula, the term b2- 4ac is called the discriminant. 
# If b2 - 4ac = 0, then the equation has two equal roots.
# If b2 - 4ac > 0, the equation has two real roots.
# If b2 - 4ac < 0, the equation has two complex roots. 
input_a = float(input("Enter the value of a: "))
input_b = float(input("Enter the value of b: "))
input_c = float(input("Enter the value of c: "))
discriminant = input_b**2 - 4*input_a*input_c
if discriminant > 0:
    root1 = (-input_b + discriminant**0.5) / (2*input_a)
    root2 = (-input_b - discriminant**0.5) / (2*input_a)
    print(f"The equation has two real roots: {root1} and {root2}")
elif discriminant == 0:
    root = -input_b / (2*input_a)
    print(f"The equation has two equal roots: {root}")
else:
    real_part = -input_b / (2*input_a)
    imaginary_part = (abs(discriminant)**0.5) / (2*input_a)
    print(f"The equation has two complex roots: {real_part} + {imaginary_part}i and {real_part} - {imaginary_part}i")

# 15. Write a program that prompts the user to enter three numbers and sorts them in ascending order. The program should print the sorted numbers
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
num3 = float(input("Enter the third number: "))
totalNum = [num1, num2, num3]
totalNum.sort()
print(f"The sorted numbers are: {totalNum[0]}, {totalNum[1]}, {totalNum[2]}")

# 16.  Write a program that prompts the user to input a character and determine the character is vowel or consonant.
import string
alphabet = list(string.ascii_lowercase)
char = input("Enter a character: ")
if char in alphabet:
    if char in "aeiou":
        print("The character is a vowel.")
    else:
        print("The character is a consonant.")
else:
    print("Invalid input.")

