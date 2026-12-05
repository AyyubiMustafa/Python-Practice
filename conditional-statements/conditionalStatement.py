# if, else
# if, elif, else

# creating varianles
age = 17
light = "Green"

# 01 - conditions If, else
if (age >= 18):
    print("can apply for CNIC") # the spacing in the start are used to combile some code, it's his part and it's called "Indentation"
    print("Can vote")
else:
    print("Can't vote")
    print("Can't applay for CNIC")
    print("Can't Drive")


# 01 - conditions If, elif, else
if (light == "Green") :
    print("You Can Go")
elif (light == "Yellow") :
    print("Look Carefully, Wait a movement!")
elif (light == "Red") : 
    print("Stop!, wait a little")
else :
    print("Drive Carefully!")


# Creating Grading System : Grade Student Based On Marks 

# Making Variable
Marks = int(input("write your marks : "))
marks = int(input("write your marks : "))

# 01 - Applaying Condition
if (Marks >= 90) :
    print("A+")
elif (Marks >= 80 and Marks < 90) :
    print("A")
elif (Marks >= 75) :
    print("B")
elif (Marks >= 60) :
    print("C")
elif (Marks >= 45) : 
    print("D")
else :
    print("Fail")


# 02 - Applaying Condition
if (marks >= 90) :
    Grade = "A+"
elif (Marks >= 80 and marks < 90) :
    Grade = "A"
elif (marks >= 75) :
    Grade = "B"
elif (marks >= 60) :
    Grade = "C"
elif (marks >= 45) : 
    Grade = "D"
else :
    Grade = "Fail"

print("Your Grade Is : ", Grade)
