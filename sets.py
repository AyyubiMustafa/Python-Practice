#               --------------------------------------  Sets In Python  -----------------------------------
# Sets are unordered collection of data type that is iterable, mutable and has no duplicate elements.
# Each element in set is unique and must be immutable (which cannot be changed).

# writing and making sets
setN1 = {77, 88, 99, 100, 200}
setN2 = {77, 88, 99, 100, 200, 77, 88} # it will not allow duplicate values
setS = {"Ayyubi", "Mustafa", "Ahmed", "Ayyubi"} # it will not allow duplicate values
setT = {"Python", "55", "true", "77", "6", "undefined", "None"}
setU1 = {22, 3, 4, 5, 6, 7, 8, 9}
setU2 = {22, 3, 10, 11}
setE = set() # empty set

# Printing the sets
print(setN1)
print(setN2)
print(setS)
print(setT)
print(type(setN1))
print(type(setT))
print(len(setT))
print(len(setN2))
print(type(setE))
print(len(setE))


#              -------------------------------  Set Methods  -----------------------------------\

# 1 - add() method : add an element in set
setE.add("Ayyubi")
setE.add("Mustafa")
setE.add("Ahmed")
setE.add("Ayyubi") # it will not allow duplicate values
setE.add(("Python", "55", "true", "77", "6", "undefined", "None")) # adding tuple in set
print(setE)
print(len(setE))
print(type(setE))

# 2 - remove() method : remove an element from set
setE.remove("Mustafa")
print(setE)

# 3 - clear() method : remove all elements from set
setE.clear()
print(setE)

# 4 - pop() method : remove a random element from set
setE.add("Ayyubi")
setE.add("Mustafa")
setE.add("Ahmed")
print(setE)
setE.pop()
print(setE)

# 5 - union() method : return a new set with all items from both sets
setU3 = setU1.union(setU2)
print(setU3)

# 6 - intersection() method : return a new set with items that are present in both sets
setU4 = setU1.intersection(setU2)
print(setU4)


#                 ----------------------- End of Sets Methods In Python  -----------------------

#                 ---------------------- Set Practice Questions In Python  -----------------------

# Q1 - you are given a list of subjects for students. assume one class room is required for each subject. how many class rooms are required for all subjects. subjects = {"Python", "JavaScript", "Html", "Css", "Bootstrap", "My SQL", "PHP"}

subjects = {"Python", "JavaScript", "Python", "Java", "Bootstrap", "Html", "Css", "Bootstrap", "My SQL", "PHP"}
print(len(subjects)) # it will return the length of subjects set which is equal to number of class rooms required

# Q2 : figure out a way to store 9 and 9.0 as a separate values in a set.
values = {9, 9.0}
print(values)

values2 = {9, 9.0, "9", "9.0"}
print(values2)  

values3 = {9, 9.0, "9", "9.0", (9, 9.0)}
print(values3)

values4 = {( 'int', 9), ('float', 9.0)}
print(values4)