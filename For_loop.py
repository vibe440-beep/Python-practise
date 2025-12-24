""" #1. Print numbers 1 to 10 using a for loop
for i in range(1,11):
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


#2. Print even numbers from 1 to 20 using a for loop.
""" for i in range(1,21):
    if i % 2 == 0:
        print("Even",i) """

#3. Find the sum of numbers from 1 to 100 using a for loop.
""" total=0
for i in range(1,101):
     total += i
print("sum =", total)    """  

#4. Print the multiplication table of 5 using a for loop.
""" for i in range(1, 11):
    print("5 ×", i, "=", 5 * i) """

#5. Print each character of a string using a for loop
""" Name = "Aman Kumar"

for ch in Name:
    print(ch)


text = "himanshu Bhati"

for ch in text:
    print(ch) """

 
#6. Reverse a string using a for loop. 
""" text = "Python"
rev = ""

for ch in text:
    rev = ch + rev
    print("Reversed string:", rev) """
 

""" Name = "Aman Kumar"
Reverse_Name = ""
for i in range(len(Name)-1,-1,-1):
    Reverse_Name = Name[i]+Reverse_Name
    print(Reverse_Name)    """ 

#7. Count the number of vowels in a string using a for loop
""" name = "Aman Kumar"
Vowels = "aeiou"
count = 0

for ch in name:
    if ch in Vowels:
        count += 1
print("vowels count =", count) """

#8. Find the largest number in a list using a for loop.
