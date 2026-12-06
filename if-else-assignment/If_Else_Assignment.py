#                             ------------------ Section A Questions -------------------

# Q - 1.
totalPurchase = int(input("Enter your total purchase amount : "))
if totalPurchase > 100:
    discount = totalPurchase * (10 / 100)
    finalPrice = totalPurchase - discount
    print("You are eligible for a discount. Your final price is : ", finalPrice)


# Q - 2.
itemNum = int(input("Enter your Product number : "))
itemsPrice = int(input("Enter your total product price :"))
if itemNum >= 5 :
    discount = itemsPrice * (15 / 100)
    finalPrice = itemsPrice - discount
    print("You are eligible for a discount. Your final price is : ", finalPrice)
else:
    print("You are not eligible for a discount. Your final price is : ", itemsPrice)


# Q - 3.
member = str(input("Are you a member of our store? (yes/no) : "))
if member == "yes":
    print("You are eligible for a discount.")
else:
    print("You are not eligible for a discount.")


# Q - 4.
holiday = str(input("Is today a holiday? (yes/no) : "))
if holiday == "yes":
    print("You are eligible for a discount.")
else:
    print("You are not eligible for a discount.")


# Q - 5.
getOneFree = int(input("Enter your item number : "))
if getOneFree % 2 == 0:
    print("You are eligible for a 'Buy One Get One Free' offer.")
else:
    print("You are not eligible for a 'Buy One Get One Free' offer.")


#                             ------------------ Section B Questions -------------------
# Tax Calculations

# Q - 6.
itemPrice = float(input("Enter your item price : "))
if itemPrice > 500:
    tax = itemPrice * (15 / 100)
else:
    tax = itemPrice * (8 / 100)
finalPrice = itemPrice + tax
print("Your total price after tax is : ", finalPrice)


# Q - 7.
annualIncome = float(input("Enter your annual income : "))
if annualIncome > 50000:
    tax = annualIncome * (20 / 100)
else:
    tax = annualIncome * (10 / 100)
print("Your income tax amount is : ", tax)


# Q - 8.
annualIncome = float(input("Enter your annual income : "))
if annualIncome < 30000:
    print("Your tax bracket is : Low Tax")
elif annualIncome < 100000:
    print("Your tax bracket is : Medium Tax")
else:
    print("Your tax bracket is : High Tax")


# Q - 9.
itemPrice = float(input("Enter your item price : "))
essential = input("Is this item essential? (yes/no) : ")
if essential == "yes":
    vat = itemPrice * (5 / 100)
else:
    vat = itemPrice * (12 / 100)
finalPrice = itemPrice + vat
print("Your final price after VAT is : ", finalPrice)


# Q - 10.
itemPrice = float(input("Enter the original price : "))
taxFree = input("Is today a tax-free day? (yes/no) : ")
if taxFree == "yes":
    finalPrice = itemPrice
else:
    tax = itemPrice * (7 / 100)
    finalPrice = itemPrice + tax
print("Your final price is : ", finalPrice)


#                             ------------------ Section C Questions -------------------
# Shopping and Billing

# Q - 11.
totalPurchase = float(input("Enter your total purchase amount : "))
if totalPurchase > 50:
    shippingFee = 0
else:
    shippingFee = 5
finalAmount = totalPurchase + shippingFee
print("Your total amount including shipping is : ", finalAmount)


# Q - 12.
totalAmount = float(input("Enter your total amount : "))
discountCode = input("Enter your discount code : ")
if discountCode == "DISCOUNT10":
    discount = totalAmount * (10 / 100)
    finalAmount = totalAmount - discount
else:
    finalAmount = totalAmount
print("Your final amount is : ", finalAmount)


# Q - 13.
totalPrice = float(input("Enter your total price : "))
if totalPrice <= 50:
    discount = 0
elif totalPrice <= 100:
    discount = totalPrice * (10 / 100)
else:
    discount = totalPrice * (20 / 100)
finalPrice = totalPrice - discount
print("Your discount is : ", discount)
print("Your final price is : ", finalPrice)


# Q - 14.
totalAmount = float(input("Enter your total purchase amount : "))
if totalAmount < 20:
    print("Minimum purchase of $20 is required.")
else:
    print("Your total amount is : ", totalAmount)


# Q - 15.
totalPurchase = float(input("Enter your purchase amount : "))
loyal = input("Are you a loyal member? (yes/no) : ")
standardPoints = int(totalPurchase)  # Assumption: 1 point for each whole currency unit spent
if loyal == "yes":
    loyaltyPoints = standardPoints * 2
else:
    loyaltyPoints = standardPoints
print("Your loyalty points are : ", loyaltyPoints)


#                             ------------------ Section D Questions -------------------
# Travel and Tickets

# Q - 16.
distance = float(input("Enter your travel distance in miles : "))
ticketPrice = float(input("Enter your ticket price : "))
if distance > 500:
    discount = ticketPrice * (20 / 100)
    finalPrice = ticketPrice - discount
else:
    finalPrice = ticketPrice
print("Your final ticket price is : ", finalPrice)


# Q - 17.
age = int(input("Enter passenger age : "))
ticketPrice = float(input("Enter ticket price : "))
if age < 12 or age > 60:
    discount = ticketPrice * (15 / 100)
    finalPrice = ticketPrice - discount
else:
    finalPrice = ticketPrice
print("Your final ticket price is : ", finalPrice)


# Q - 18.
ticketPrice = float(input("Enter the standard ticket price : "))
weekend = input("Is the ticket for a weekend? (yes/no) : ")
if weekend == "yes":
    surcharge = ticketPrice * (10 / 100)
    finalPrice = ticketPrice + surcharge
else:
    finalPrice = ticketPrice
print("Your final ticket price is : ", finalPrice)


# Q - 19.
baggageWeight = float(input("Enter total baggage weight in kg : "))
if baggageWeight > 20:
    extraWeight = baggageWeight - 20
    baggageFee = extraWeight * 10
else:
    baggageFee = 0
print("Your extra baggage fee is : ", baggageFee)


# Q - 20.
daysInAdvance = int(input("How many days in advance is the ticket booked? : "))
ticketPrice = float(input("Enter ticket price : "))
if daysInAdvance > 30:
    discount = ticketPrice * (10 / 100)
    finalPrice = ticketPrice - discount
else:
    finalPrice = ticketPrice
print("Your final ticket price is : ", finalPrice)


#                             ------------------ Section E Questions -------------------
# Grades and Performance

# Q - 21.
marks = float(input("Enter student's marks : "))
if marks >= 40:
    print("Pass")
else:
    print("Fail")


# Q - 22.
marks = float(input("Enter student's score : "))
if marks >= 90:
    print("Grade : A")
elif marks >= 75:
    print("Grade : B")
elif marks >= 50:
    print("Grade : C")
else:
    print("Grade : F")


# Q - 23.
marks = float(input("Enter student's score : "))
assignments = input("Has the student completed all assignments? (yes/no) : ")
if assignments == "yes":
    marks += 5
print("Final marks are : ", marks)


# Q - 24.
attendance = float(input("Enter student's attendance percentage : "))
if attendance >= 75:
    print("Student is eligible to take the exam.")
else:
    print("Student is not eligible to take the exam.")


# Q - 25.
grade = input("Enter student's grade : ")
familyIncome = float(input("Enter annual family income : "))
if grade == "A" and familyIncome < 30000:
    print("Student is eligible for a scholarship.")
else:
    print("Student is not eligible for a scholarship.")
