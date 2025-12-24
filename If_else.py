#1. Write a program to check if a number is positive or negative.

""" num = float(input("Enter a number: "))

if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero") """

#2. Write a Python program to check whether a number is even or odd using if-else.
""" num = float(input("Enter a number: "))

if num % 2 != 0:
    print("Odd number")
else:
    print("Even number") """


#3. Write a program to input a person's age and print 'Minor' if less than 18, 'Adult' if between 18 and 60, and 'Senior' if 60 or above.
""" age = int(input("Enter age: "))

if age < 18:
    print("Minor")
elif age < 60:
    print("Adult")
else:
    print("Senior") """

#4. Write a program that checks if a character entered is a vowel or a consonant.
""" character = input("Enter a character: ").lower()

if character in ['a', 'e', 'i', 'o', 'u']:
    print("Vowel")
else:
    print("Consonant") """

#5. Write a Python program to check if a number is divisible by 3 and 5 both.
""" num = int(input("Enter a number: "))

if num % 3 == 0 and num % 5 == 0:
    print("Divisible by both 3 and 5")
else:
    print("Not divisible by both 3 and 5") """

#6. Write a Python program to input marks of a student and print the grade: - 90-100 → A - 80-89 → B - 70-79 → C - 60-69 → D - <60 → F
""" marks = int(input("Enter marks: "))

if 90 <= marks <= 100:
    print("Grade A")
elif 80 <= marks <= 89:
    print("Grade B")
elif 70 <= marks <= 79:
    print("Grade C")
elif 60 <= marks <= 69:
    print("Grade D")
else:
    print("Grade F") """

#7. Write a program that takes input for two numbers and prints which one is greater or if they are equal
""" a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

if a > b:
    print("First number is greater")
elif a < b:
    print("Second number is greater")
else:
    print("Both are equal") """


#8. Write a program that checks whether a year is a leap year or not.
""" year = int(input("Enter year: "))

if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print("Leap year")
else:
    print("Not a leap year") """

#10. Write a calculator program that takes two numbers and an operator (+, -, *, /) from the user and performs the operation using if-elif-else.
""" 
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
op = input("Enter operator (+, -, *, /): ")

if op == "+":
    print("Result:", num1 + num2)
elif op == "-":
    print("Result:", num1 - num2)
elif op == "*":
    print("Result:", num1 * num2)
elif op == "/":
    if num2 != 0:
        print("Result:", num1 / num2)
    else:
        print("Error: Division by zero")
else:
    print("Invalid operator") """

#9. Write a Python program that simulates a simple login system with a stored username and password. Use if-else to check credentials
""" username = "Aman"
Password = "Kumar1234"

un = input("enter username")
ps = input("enter Password")

if (username==un and Password==ps):
    print("you are Login")
else:
    print("Invalid credentials") """


number = float(input("Enter a number: "))

if number in [10,20,30,40,50,60,70,80,90,100]:
    print("yes")

else:
    print("No")