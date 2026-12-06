#                     ------------------------- For Loop -------------------------

# Q - 1.
for i in range(11):
    print(i)  

# Q - 2.
for i in range(51) :
    if i % 2 == 0 :
        print(i)
    else :
        pass

# Q - 3.
for i in range(51) :
    if i % 2 != 0 :
        print(i)
    else :
        pass

# Q - 5.
N = int(input("Enter the value of N: "))
sum = 0
for i in range(1, N + 1):
    sum += i
print("The sum of numbers from 1 to", N, "is:", sum)

# Q - 6.
multiNum = int(input("Enter Number You want to multiply :"))
endNum = int(input("Enter multiplication Ending number :"))
for i in range (1, endNum + 1):
    print(multiNum, "X", i, "=", multiNum * i)

# Q - 7.
for i in range (20, 0, -1) :
    print(i)

# Q - 8.
# Write a program to count how many digits exist in a number using a loop. * Input: 45892 * Output: 5
num = int(input("Enter a number: "))
count = 0
while num > 0:
    num //= 10
    count += 1
print("The number of digits in the number is:", count)
