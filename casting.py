""" #1. Convert a string "123" into an integer and add 10. What is the result?
number = int("123")
result = number + 10
print(result)

#2. Write a Python program to convert a floating-point number 45.67 into an integer.
number = 45.67
converted = int(number)
print(converted)

#3. Convert the string "56.78" into a float and multiply it by 2.
number = float("56.78")
result = number * 2
print(result)

#4. Given a list of string numbers ["1", "2", "3", "4"], convert all elements into integers.
numbers = ["1", "2", "3", "4"]
converted = list(map(int, numbers))
print(converted)

#5. Convert an integer 100 into a string and print its type.
number = 100
converted = str(number)
print(type(converted))


number = ["100, 56, 76, 98"]
converted = (number)
print(type(converted))
 """

""" #6. Convert a boolean value True into an integer. What output will you get?
num = int(True)
print(num)

#7. What happens when you try to convert the string "abc" into an integer using int("abc")?
num = int("aman")
print(num)
 """

""" #8. Write a Python program to convert a tuple of numbers (10, 20, 30) into a list of strings
numbers = (10, 20, 30)
result = list(map(str, numbers))
print(result) """

""" #9. Convert the integer 255 into its binary, octal, and hexadecimal string formats
num = 255
converted = str(binary, octal, hexadecimal(num))
print(converted)
 """

""" #10. Write a Python program to take user input (as a string) and convert it to float, then display the result
num = input("Enter number")
print(float(num))
 """