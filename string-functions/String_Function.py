# these are some specific strings function which perform some specific work.

# let's create some variables
Name = "Ayyubi"
mName = "Mustafa"
lName = "Ahmed"
age = 17
lQualification = "matric"
lIQualification = "Hafiz"
currentDiplome = "DAE in SET, Modren web and application development, ADSE"

# Using function

# 01 - .endwith("")
print(lQualification.endswith("ric"))
print(mName.endswith("afa"))
print(lName.endswith("afa"))

# 02 - .capitalize()
print(lQualification.capitalize()) # it only capitilize this one print if we want to modify his value FL to capitale then we can ->
lQualification = lQualification.capitalize() # now they modified his value
print(lQualification)

# 03 - .replace("", "")
print(currentDiplome.replace("DAE", "Diploma assosiate Engineering")) # this F will replace old value with new value
# print(age.replace("17", "17.5")) # it will give error Because of these function only work on strings

# 04 - .find("")
print(currentDiplome.find("m")) # it will find and give us his index num
print(Name.find("Q")) # if the given value does't exist it will return -1

# 05 - .count("")
print(mName.count("a")) # it will count the occurence of the word that how many time it appears
print(Name.count("y"))
print(Name.count("Q")) # if it does't exist it will return 0

# 06 - len("")
print(len(currentDiplome))
print(len(Name))
