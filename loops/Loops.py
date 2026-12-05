#          -------------------------------------- Loops In Python --------------------------------------          #

#     Loops are used for repeating a block of code multiple times. Python has two types of loops: for loops and while loops.

# 1 - while loop : A while loop is used to execute a block of code as long as a specified condition is true. The syntax of a while loop is: 

# let's say we want to print numbers from 1 to 5 using a while loop. The code would look like this:
i = 1
while i <= 5:
    print(i)
    i += 1 # Increment the value of i by 1
print("This is a while loop example. Loop Ended")

# another one from 5 to 1
i = 5
while i >= 1 :
    print(i)
    i -= 1 # Decrement the value of i by 1
print("This is a while loop example. Loop Ended")


#                   ------------------- While Loop Questions -------------------

# Q1 - Write a while loop that prints numbers from 1 to 100.
i = 1
while i <= 100 : 
    print (i)
    i += 1 
print("While Loop Question 1 Ended")

# Q2 - Write a while loop that prints Numbers from 100 to 1.
i = 100
while i >= 1 : 
    print(i)
    i -= 1
print("While Loop Question 2 Ended")

# Q3 - print a mutiflication table of a given number using while loop.
n = int(input("Enter a number to print its multiplication table: "))
m = 1
while m <= 20 :
    print(n *m)
    m += 1
print("While Loop Question 3 Ended")

# Q4 - print the elements of the following list using while loop. [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
lst = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
i = 0
while i < len(lst) :
    print(lst[i])
    i += 1
print("While Loop Question 4 Ended")

# Q4 - print the elements of the following list using while loop. ["RDJ", "Ayyubi Mustafa", "SRK", "Hrithik Roshan", ]
lst = ["RDJ", "Ayyubi Mustafa", "SRK", "Hrithik Roshan"]
i = 0
while i < len(lst) :
    print(lst[i])
    i += 1
print("While Loop Question 4 Ended")

# Q5 - Search for a x number in this tuple using while loop. (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
tup = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
x = int(input("Enter a number to search in the tuple: "))
i = 0
while i < len(tup):
    if x == tup[i]:
        print(f"{x} is found in the tuple at index {i}")
        break
    i += 1
else:
    print(f"{x} is not found in the tuple")


#                ------------------------- Break and Continue Statements in While Loop -------------------------

# 1 - Break Statement : The break statement is used to exit a loop prematurely when a certain condition is met. When the break statement is encountered, the loop terminates immediately, and the program continues with the next statement after the loop. OR - Used to exit the loop when a certain condition is met.
b = 1
while b <= 5 :
    print(b)
    if (b == 4):
        break
    b += 1
print("This is a break statement example. Loop Ended")

# i = str(input("Enter a name to search in the list: "))
# N = ["Ayyubi", "Mustafa", "Ahmed", "Kazimi"]
# while i in N:
#     if i == N[0]:
#         print(f"{i} is found in the list")
#     else:
#         print(f"{i} is not found in the list")
# print("This is a break statement example. Loop Ended")


# 2 - Continue Statement : The continue statement is used to skip the current iteration of a loop and move on to the next iteration. When the continue statement is encountered, the remaining code inside the loop for that iteration is skipped, and the loop proceeds to the next iteration. OR - Used to skip the current iteration of a loop and move on to the next iteration.   Or  - Used to skip the current iteration of a loop when a certain condition is met and continue with the next iteration.
i = 1
while i <= 20:
    if (i % 2 == 0):
        i += 1
        continue
    print(f"{i} is an odd number")
    i += 1

i = 1
while i <= 20:
    if (i % 2 != 0):
        i += 1
        continue
    print(f"{i} is an even number")
    i += 1


#                         ---------------- For Loop Statement in Python -------------------------
# For Loop : A for loop is used to iterate over a sequence (such as a list, tuple, string, or range) and execute a block of code for each item in the sequence. oR - for sequencal traversal. The syntax of a for loop is: 
lst = [1, 5, 10, 15, 20]
for i in lst :
    print(i)

lst = ["Ayyubi", "Mustafa", "Ahmed", "Kazimi"]
for name in lst :
    print(name)

str = "Hello, World!"
for char in str :
    print(char)

name = "Ayyubi Mustafa"
for char in name : 
    print(char)
else :
    print("This is a for loop example. Loop Ended")

nameList = ["Ayyubi", "Mustafa", "Ahmed", "Kazimi"]
for name in nameList :
    if name == "Ahmed" :
        print(f"{name} is found in the list")
        break
else :
    print(f"{name} is not found in the list")



#                          ----------------------- For Loop Questions -----------------------
# Q 1 - print the elements of the following list using for loop. [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
lst = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
for i in lst :
    print(i)

# Q 2 - search for a x number in this tuple using for loop. (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
tup = (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
for i in tup : 
    if (i == 11) :   
        print("Number Is Found")
        break
    else :
        print("Searching ..........")
else:
    print("Not Found")

# Q - 3 : WAP to find the sum of the numbers
x = 8
sum = 0
for i in range(1, x+1):
    sum += i
else:  
    print("Total sum = ", sum)
    



#                        --------------- Nested Loops in Python ---------------
# Nested Loops : A nested loop is a loop that is placed inside another loop. The inner loop is executed for each iteration of the outer loop. Nested loops are often used when working with multi-dimensional data structures or when you need to perform repetitive tasks within a loop.
lst1 = [1, 2, 3]
lst2 = ['A', 'B', 'C']
for i in lst1:
    for j in lst2:
        print(f"Outer Loop: {i}, Inner Loop: {j}")
        if i == 2 and j == 'B':
            print("Breaking out of the inner loop")
            break
        else:
            print("Continuing with the inner loop")
    else:
        print("Inner loop completed without break")
else:
    print("Outer loop completed without break")


#                         --------------  ------- Range Function in Python --------------- ------------
# Range Function : The range() function is a built-in function in Python that generates a sequence of numbers. It is commonly used in for loops to iterate over a specific range of values. The range() function can take one, two, or three arguments, depending on how you want to define the sequence.
# 1 - range(stop) : Generates a sequence of numbers from 0 to stop-1. The stop value is exclusive, meaning it is not included in the sequence.
for i in range(34):
    print(i)
else:
    print("This is a range function example. Loop Ended")

for i in range (5, 15, 3): # Generates a sequence from 5 to 14 with a step of 3
    print(i)
else:
    print("This is a range function example. Loop Ended")

for i in range (1, 101, 2): # Generates a sequence from 5 to 14 with a step of 3
    print(i)
else:
    print("This is a range function example Odd numbers")

for i in range (2, 101, 2): # Generates a sequence from 5 to 14 with a step of 3
    print(i)
else:
    print("This is a range function example Even numbers")

for i in range (100, 0, -1) :
    print(i)
else:
    print("Decresing value")


#           ------------------------------ Pass Statement --------------------------------
# Pass : statement is does nothing. it is used as a place holder for future code
for i in range(9, 100):
    pass
else: 
    print("We'll come back")