#1 Print numbers from 0 to 9 using range.

""" for i in range(0,10):
    print(i) """

#2 Print even numbers from 2 to 10 using range.

""" for i in range(2,10):
    if i % 2 == 0:
        print("even", i) """

#3 Print all numbers from 5 to 15 using range.        
""" for i in range(5,16):
    print(i) """

#4 Create a list from 0 to 5 using range and list() function.    
""" numbers = list(range(0, 6))
print(numbers)
 """

#5 What will range(5, 15, 2) produce? Write a program to print it.

""" for i in range(5, 15, 2):
    print(i) """

#6 Use range to print numbers in reverse from 10 to 1.

""" for i in range(10, 0, -1):
    print(i) """

#7 Print all multiples of 3 between 1 and 30 using range.

""" for i in range(3, 31, 3):
    print(i) """

#8 What is the output of list(range(10, 0, -2))? Explain.

""" numbers = list(range(10, 0, -2))
print(numbers) """

""" for i in range(10, 0, -2):
    print(i) """

#9 Use a for loop and range to calculate the sum of numbers from 1 to 100.

""" total=0

for i in range(1,101):
     total += i
print("sum =", total)
 """
#10 Check if a number exists in a given range or not (e.g., is 15 in range(10, 21)?).

""" number = 15

if number in range(10,21):
    print("exists")

else:
    print("Not") """
