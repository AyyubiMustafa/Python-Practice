# An operators are symbols that perform certain operation between operands.
# 01 - arithmetic operator : +, -, %, *, /, %, *
# 02 - Relational / comparision operators : ==, !=, <, >, =<, =>
# 03 - Assignment Operators : =, +=, -=, *=, /=, %=, **=
# 04 - Logical operators : not, and, or

# 01 - arithmetic operator
# making variables
a = 47
b = 53
c = 1000
d = 299

# suming variables
Sum = a + b
sub = b - a
multi = a * b
div = c / a
modu = c % a # we use this when we want to find the reminder
pow = c ** a # we use this to power some value like c into power a 

# Printing variables
print(Sum)
print(sub)
print(multi)
print(div)
print(modu)
print(pow)


# 02 - Relational / compirision operators
# making variables
e = 47
f = 53
g = 109
h = 109

# suming variables
eq = g == h # we use this to compare two values equallity like does a = b
noeq = e != f # we use this to compare two values not equallity like does a != b
geq = e >= f # we use this to compare two values greater or equal like does a >= b
leq = e <= f # we use this to compare two values <= like does a <= b
g = g > h # we use this to compare two values > like does a > b
l = e < f # we use this to compare two values < like does a < b 

# printing R / C operators
print(eq)
print(noeq)
print(geq)
print(leq)
print(g)
print(l)


# Assignment Operators
# initializing variables
i = 10
j = 50
k = 100
l = 30
m = 35
m = 5

# applaying assignment Operators
i += 10
j -= 40
k /= 10
l *= 2
m **= 2
# printing variables
print(i)
print(j)
print(k)
print(l)
print(m)


#  04 - Logical operators
# it will answer in Boolean
# 4.1 = Not Operators
a = 20
b = 30

# printing them
print(not (True)) 
print(not (False)) # it will work in single values
print(not (a > b)) # it will print oposite of the true like in real a < b but we use not ope. so in  returne they print a > b = true

# 4.2 = AND operators
false = True # it will work on two values or more
true = True # it will true when both values are same
nm = "Ayyubi"
mn = "Mustafa" # in print it will be return false
numb1 = 100
numb2 = 100
number1 = 20
number2 = 32

# printing and operators
print("print operators : ", false and true)
print("printing Operators: ", nm and mn) # if their are two str i will return the second str value
print (numb1 and numb2)
print(number1 and number2)

# 4.2 = Or operators
f = True # it will work on two values or more
t = False # it will true when one values are true
nme = "Ayyubi"
mne = "Mustafa" 
numb12 = 100
numb21 = 100
number13 = 20
number32 = 32

# printing and operators
print("Or operators : ", f or t)
print("or Operators: ", nme and mne) # if their are two str i will return the second str value
print (numb12 and numb21)
print(number13 and number32)
print((numb12 == numb21) or (numb12 > numb21))
print((number32 > number13) or (number32 < number13))
print((number13 == number32) or (number32 < number13))

