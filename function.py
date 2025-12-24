""" def sum():
    a = 45
    b = 9
    sum = a+b
    return sum

print(sum()) """

""" def sum():
    a = 8
    b = 6
    sum = a+b
    print(sum)

sum() """

""" with arguments and parameters """

""" def sum(a,b):
    total = a+b
    return total

print(sum(6,7)) """


""" #1. Write a function that takes a name as input and prints "Hello, <name>!". 
name = input("Enter your name: ")

def function(name):
    print("Hello,", name + "!")

function(name)


#2. Write a function that takes two numbers and returns their product. 
def product(a, b):
    return a * b
print(product(8,9)) 

#3. Write a function that checks if a number is even or odd. 
def even_or_odd(num):
    return "Even" if num % 2 == 0 else "Odd"
print(even_or_odd(4))

#4. Write a function that takes a list of numbers and returns the maximum number. 
def max_number(numbers):
    return max(numbers)

numbers = [3, 7, 2, 9, 5]
print("Maximum Number:", max_number(numbers))

#5. Write a function that counts the vowels in a given string. 
def count_vowels(text):
    vowels = "aeiouAEIOU"
    return sum(1 for char in text if char in vowels)

print("Vowel Count:", count_vowels("Hello World"))

 
#6. Write a function that calculates the factorial of a number using recursion.
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

print("Factorial:", factorial(5))
 
#7. Write a function that accepts any number of numbers (*args) and returns their average. 
def average(*args):
    return sum(args) / len(args) if args else 0

print("Average:", average(10, 20, 30, 40))

#8. Write a function that accepts a dictionary of student names and marks, and returns the name of the student with the highest marks. 
def top_student(students):
    return max(students, key=students.get)

students = {"Alice": 85, "Bob": 92, "Charlie": 88}
print("Top Student:", top_student(students))

#9. Write a function that takes a sentence and returns a dictionary with the word count of each word. 
def word_count(sentence):
    words = sentence.split()
    count = {}
    for word in words:
        count[word] = count.get(word, 0) + 1
    return count

print("Word Count:", word_count("hello world hello"))

#10. Write a function that takes two lists and returns their intersection (common elements).
def list_intersection(list1, list2):
    return list(set(list1) & set(list2))

list1 = [1, 2, 3, 4]
list2 = [3, 4, 5, 6]
print("List Intersection:", list_intersection(list1, list2)) """


New_list =[]
for i in range(1,11):
   nums = float(input("Enter number: "))
   New_list.append(nums)
print("List:", New_list)   

for num in New_list:
   if num % 2 == 0:
      print(num, "Even")
   else:
       print(num, "odd")  
    

      
      
   
   




























""" for i in range(1,11):
    print(i) """


""" for i in range(1,51):
    if i % 2 == 0:
        print("Even",i) """

""" for y in range(1,11):
    if y % 2 != 0:
        print(y) """


""" for u in range(1,51):
    if u == 35:
      break
    print(u) """

""" for a in range(1,51):
    if a == 35:
      continue
    print(a) """

