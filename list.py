# List : a build-in Data type that can store set of value.
# it can store element of different data type (int, float, strings, etc.).

#                           -------------------- making List  -----------------
Ayyubi = ["Ayyubi Mustafa", "Software Engineering", 1122, 4]
Std_info = ["Mustafa ahmed", "frontend Software Engineering", 1122, "AIT"]

# printing list
print(Ayyubi)
print(type(Ayyubi))

# list is mutable and itreable
#                                --------------- Indexing ----------------
ind = Ayyubi[0] # now we indexing the value which is one 0 index no 
ind2 = Ayyubi[2]
ind3 = Ayyubi[0][0] # if we have to itreat the value which is inside a index no. we can
ind4 = Std_info[3]
ind5 = Std_info[1][0]

# printing idexing
print(ind)
print(ind2)
print(ind3)
#print(Ayyubi[6]) # it will give error if we give him wrong I. no
print(ind4)
print(ind5)


#                                   ----------- Slicing in List  --------------
# making variables
AM = ["Ayyubi@Mustafa", "#Software_Engineering", 890218, "SMIT"]
AMI = ["Mustafa ahmed", "frontend Software Engineering","Aptech"]

# slicing in list
SNS = AM[0 : 1] # if we want to slice from index 0 - 1
SNaS = AM[0][0 : ] # inside and clear 
SNaI = AMI[0 : 3 : 2]# if we want to slice but in jumps
SNAI = AMI[-1: ][0 : ]

# printing Slicing
print(SNS)
print(SNaS)
print(SNaI)
print(SNAI)


# ----------------------------------------------- End Of Slicing & Indexing ---------------------------------------------------------


#                                          ----------- Methodds In List --------------

#   01 -                              .append() : it will append and add value in the last of the list

#                                                      making list
list1 = ["Ayyubi","Muhammad", "Mustafa"]
list2 = [77, 0, 66]

#                                                     Appending values
list1.append("Ahmed") # it will append ahmed in last of the list.
list2.append(44)

#                                                        printing
print(list1)
print(list2)

#   02 -                              .sort() : it will arring value of the list in order
list1.sort()# it will arrage list value in asending order
print(list1)
list1.sort(reverse=True) # now it will return in desending order
print(list1)
list1.sort()# it will arrage list value in asending order
print(list2)
list2.sort(reverse=True) # now it will return in desending order
print(list2)

#   03 -                             .reverse() : it reverse full list values
list2.reverse()# it will reverse list value 
print(list2)

#   04 -                             .insert() : it will insert value in spicefic index number
list1.insert(4 , "kazimi")
print(list1)
list2.insert(1, 11)
print(list2)

#   05 -                             .insert() : it will remove the first occurence of the element
list2.remove(66)
list1.remove("Ahmed")
print(list1)
print(list2)

#   06 -                             .pop() : it will delete value in spicefic index number
list2.pop(0) # 0 is a index number
list1.pop(3) # it wil delete the value of 3 index number
print(list1)
print(list2)




# ----------------------------------------------- End Of List[] ------------------------------------------------------------------

# ----------------------------------------------- Q&A Of List[] ------------------------------------------------------------------
# Q1 : WAP to ask the user of their three favorite movie and store them in a list
movies = []
mov1 = input("Enter Your 1st Fav movie name : ")
movies.append(mov1)
mov2 = input("Enter Your 2st Fav movie name : ")
movies.append(mov2)
mov3 = input("Enter Your 3st Fav movie name : ")
movies.append(mov3)

# Printing
print(movies)

# Q2 - write a program to check if list is contain of palindroms of element.
#   ---- Palindroms : are words which can pronount as same as from both side like ma'am, racecar

# Making valiables 
palC1 = [1, 3, 7, 3, 1]
palC2 = ["AMMA", "AMMA"]
palC3 = [1, 2, 3, 4, 5]
palC4 = ["Ayyubi", "Mustafa"]

# now chcking if they are palindroms or not
# copying
copyPalC1 = palC1.copy()
copyPalC2 = palC2.copy()
copyPalC3 = palC3.copy()
copyPalC4 = palC4.copy()

# reversing
copyPalC1.reverse()
copyPalC2.reverse()
copyPalC3.reverse()
copyPalC4.reverse()

# checking
if (copyPalC1 == palC1) : 
    print("Palindrom")
else : 
    print("Not Palindrom")


if (copyPalC2 == palC2) : 
    print("Palindrom")
else : 
    print("Not Palindrom")


if (copyPalC3 == palC3) : 
    print("Palindrom")
else : 
    print("Not Palindrom")


if (copyPalC4 == palC4) : 
    print("Palindrom")
else : 
    print("Not Palindrom")
    

Grade = ["C", "D", "A", "A", "B", "A", "K", "A"]
Grade.sort()
print(Grade)
