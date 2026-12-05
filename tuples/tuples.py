#   --------------------------    ------               tuple in Python              ------   ------------------------------------------
#        ---  A build-in data types that allow us to create a immutable swquance of values 



# let's create a tuple.
tupS = ("Ayyubi", "Muhammad", "Mustafa", "Ahmed")
tupN = (88, 99, 54, 45, 77, 66)
tupSN = ("Ayyubi", 1122, "AIT", 1122)
tupSN2 = ("Mustafa Ahmed", 890218, "SMIT")

# printing tuple and finding type
print(tupS)
print(tupN)
print(tupSN)
print(tupSN2)
print(type(tupSN2))

# sclicable and indexing we can slice and indice value in tuples
print(tupSN[0 : : 2])
print(tupSN2[2])
print(tupN[: : 2])
print(tupS[: : 2])
print(tupS[0][0 : 6])


#                 ----------------- Methods In Tuples ---------------

#   01 - .index() : it  will return index of first occurence of a value
print(tupN.index(99))
print(tupS.index("Ayyubi"))

#   02 - .count : count total occurence of the value
print(tupSN.count(1122))
print(tupSN2.count(890218))
print(tupSN2.count(920218)) # if the value is not avalible it will return 0


#                           ------------------------ Q&A --------------------------

# Q1 : WAP to to count the number of student with A grade in the following tuple ("C","D","A","A","B","A" , "K", "A")
Grade = ("C", "D", "A", "A", "B", "A", "K", "A")
TC = Grade.count("A")
print(TC)