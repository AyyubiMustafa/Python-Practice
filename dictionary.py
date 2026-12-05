#       -------------------------------------------------  Dictionary ------------------------------------------------------------
#          1 - Dictionary are used to store data in key value pairs
#          2 - Dictionary are Unordern, Mutable, and don't allow dublicate value
#          3 - Dictionary are create by {} curly braces

stdInfo = {
    'name' : "Ayyubi",
    'GR.No' : 1122,
    'Department' : "Software Engineering",
    'Section' : "C",
    'is_adult' : True,
    'marks' : 94.7,
    'subjects' : ["My SQL", "Python", "JavaScript", "PHP", "Ms Office", "Html & Css"], # we can store list in dic
    'today_topics' : ("arrey", "Set", "Dictionary") # we can also store tuple in dic
}

print(stdInfo)
print(type(stdInfo))

# we write key name for accessing the values in Dictionary
rV = stdInfo["name"]
print(rV)

# we can also replace and assign new values in dict
stdInfo["name"] = "Ayyubi Mustafa" # it will replace the name
stdInfo["marks"] = 98.3
stdInfo["lang"] = ["Html", "Css", "JS", "Python"] # it will add new key : value pair in stdInfo
print(stdInfo)

#                                       ---------------- Nested Dictionary --------------------

# we can also create nested dictionary
# Dictionary inside dictionary

Ayyubi = {
    'fullName' : "Ayyubi Mustafa Ahmed", 
    'DOB' : "2/5/2009",
    'skills' : {
        'stractralLanguages' : "Html",
        'stylingLanguages' : "Css",
        'frameWorks' : "Bootstrap",
        'scriptingLanguages' : "JavaScript",
        'programingLanguages' : "Python"
    }
    
}

# indexing and slicing
print(Ayyubi["DOB"])
print(Ayyubi["fullName"])
print(Ayyubi["skills"]["frameWorks"])

#                                       ---------------- Dictionary Methods --------------------

# 1 - .KEYS : return all keys availible in Dictionary
print(stdInfo.keys())
print(Ayyubi.keys())

# 2 - .VALUES : return all keys availible in Dictionary
print(stdInfo.values())
print(Ayyubi.values())

# 3 - .ITEMS : return all keys & values pair availible in Dictionary
print(stdInfo.items())
print(Ayyubi.items())

# 4 - .GET : return all keys according to value availible in Dictionary
print(stdInfo.get("name"))
print(Ayyubi.get("fullName"))
print(Ayyubi["fullName"]) # if the key is not availible in the dictionary it will give error but if we use .get() method it will return None

# 5 - .update : Update the value of key in Dictionary
print(stdInfo.update({"name" : "Ayyubi Mustafa"}))
print(Ayyubi.update({'CC' : "Html, Css, JS, Bootstrap, Python, Git & GitHub"})) # it will add new key : value pair in Ayyubi



#                         ----------------- End of Dictionary In Python  -----------------------

#                 ---------------------- Dictionary Practice Questions In Python  -----------------------

# Q1 - Store Following Words Meanings in Dictionary and print them. 'table' : 'a piece of furniture', 'list of figures and facts', 'cat' : a small animal'
words_meanings = { 
    'table' : 'a piece of furniture',
    'list' : 'a list of figures and facts',
    'cat' : 'a small animal'
}
print(words_meanings)

# Q2 - WAP to enter marks form the user of three 3 Subjects and store them in a Dictionary. start within empty dictionary and then add the values in it. finally print the dictionary. use subject name as key and marks as value. (use input() function to take input from user)
marks = {}    
PHP = int(input("Enter marks of PHP : "))
Python = int(input("Enter marks of Python : "))
JavaScript = int(input("Enter marks of JavaScript : "))
marks.update({"PHP" : PHP})
marks.update({"Python" : Python})  
marks.update({"JavaScript" : JavaScript})
print(marks)