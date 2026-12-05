# strings is a datatype which store a sequence of characters
# initinalizing strings

# we alway write string in qutation
firstName = 'Ayyubi'
middleName = "Muhammad"
lastName = """Mustafa"""
aboutMe = """My Name Is Ayyubi Mustafa Ahmed. I'm a student of DAE in Software Engineering (aligarh institute of tecnology, Karachi).\nMy favirot Subjects and fields is Programming, Psychology and Philosophy \n and as will as a little intrest in history.\n I'm a Hafiz Quran too. """

# Printing variables
print(firstName)
print(middleName)
print(lastName)
# Concatinating Variables & Printing : concatination is the merging of variables
fullName = firstName + middleName + lastName
print(fullName)
print(aboutMe)
print(len(aboutMe)) # len() is a function through which we find the lenth of a variable value



# indexing In Python 
# Indexing : When we write something, characters, etc in strings so python give it numbers to everyword and it's start from zero 0 - .... like (Ayyubi) and it's indexing is like this a = 0 y = 1 y = 2 u = 3 b = 4 i = 5




# So now let's indising something 
# Firstly create a variables
x = "Indising"

# first var num then [there index number]
F1 = x[3] # so it will indise i (which is after d)
F2 = x[5] # so it will indise i (which is after s)
F3 = x[7] # so it will indise g (which is after n)

# Printing them
print(F1)
print(F2)
print(F3)
print(x[1]) # We can directly index the charicter throung print 





# Slicing In Python
# Slicing : is the accessing a part of a string like to range ( 2 : 10)



# So now let's Slice something 
# Firstly create a variables
y = "Indexing & Slicing"

# first var num then [there index number]
F4 = y[10:19] # so it will slice Slicing (which is after &)
F5 = y[0:8] # so it will slice indexing
F6 = y[:] # so it will Slice all because both are not defined strating point and ending too
F7 = y[: :2] # if we have to slice value in jump type like skip one and slice another then skip and slice 
F8 = y[-7 : -1] # if we have have to slice value in - indexing it will slice 
F9 = y[-1 : -8 : -1] # so now it will slice from the opposite side

# Printing them
print(F4)
print(F5)
print(F6)
print(F7)
print(F8)
print(F9)

