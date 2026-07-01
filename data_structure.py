# List
my_list = [1, "apple", True, 3.14, "banana"]
my_list.remove("apple")
print(len(my_list))
print(my_list)

# Tuples (immutable)
numbers = (1,2,3,5,6)
fruits = ("apple", "banana", "cherry")
single_element = (2,) # Note the comma
fruit = ("mongo",)
my_fruits = fruit + fruits
print(my_fruits)

# Dictionary
# Keys are unique and immutable, and values can be any type
person = {"name": "Koeng", "age": 20, "height": 1.72}
print(person)

# Essential Dictionary method
print( person.keys())
print( person.values())
person.update( {"age": 21, "city": "New York"} )
print(person)

# Access value
print(person["name"])

# Adding items
person["job"] = "Developer"
print(person)

# Updating item
person["age"] = 30
print(person)

# Removing items
del person['age']
print(person)