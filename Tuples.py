""" #• Q1. Create a Tuple of Cities 
#Scenario: You want to store a list of Indian metro cities. 
#How do you create a tuple with city names like Delhi, Mumbai, Kolkata, Chennai?
cities = ("Delhi", "Mumbai", "Kolkata", "Chennai")
print(cities)

#Q2. Access a Tuple Element
#You want to access the 2nd city from the tuple. How do you retrieve the element at index 1?
second_city = cities[1]
print("Second city:", second_city)

#Q3. Tuple Length
#You want to know how many cities are in your travel plan. How do you find the length of a tuple?
num_cities = len(cities)
print("Number of cities:", num_cities)

#Q4. Check Existence of an Element
#You want to check if “Bangalore” is in the tuple. How do you check if a value exists in a tuple?
exists = "Bangalore" in cities
print("Is Bangalore in cities?", exists)

#Q5. Iterating Over Tuple Elements
#You want to print all items in a read-only configuration. How can you iterate over a tuple?
print("Cities in the tuple:")
for city in cities:
    print(city)
 """

#Q6. Tuple vs List
#You want to store data that must not change. What is the difference between a tuple and a list in Python?
list_city=["Delhi", "Mumbai", "Kolkata", "Chennai"]
list_city.append("noida") #work done

print(list_city)

tuple_city=("Delhi", "Mumbai", "Kolkata", "Chennai")
tuple_city.append("noida") #error
print(tuple_city)


 #Q7. Convert List to Tuple
#You want to make a configuration list immutable. How do you convert a list to a tuple?
config_list = ["setting1", "setting2", "setting3"]
config_tuple = tuple(config_list)
print(config_tuple) 