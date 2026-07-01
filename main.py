# Single-quote string
single_quote_str = 'Hello, world!'

# Concatenation (combine)
first_name = 'Tongkoeng'
last_name = 'Suon'

full_name = last_name + ' ' + first_name
print(full_name)

# Repetition
echo = 'Hello ' * 6
print(echo)

# Indexing - start from zero
text = 'ABC'
print(text[-1]) # 0 = A, -1 = C

# String Slicing
fruit = 'Mango'
print( fruit[1:4] ) # start from a to g
print( fruit[1:] )

# String method
text1 = "Hello, world!"
print( text1.upper() )
print( text1.lower() )
print( text1.title() )
print( text1.swapcase() )
print( text1.isupper() )
print( text1.islower() )
print( text1.istitle() )
print( text1.swapcase() )

# String Formatting format() and f string f""
name = 'John'
age = 22
greeting = 'Hello, {}. You are {} years old'.format(name, age)
# f string
greetings = f"Hello, {name}. You are {age} years old"
print(greeting)
print(greetings)

# For loop
fruits = ['apple', 'banana', 'cherry']
for element in fruits:
    print(element)
    if element == 'banana':
        print('This a banana')
        continue

def greet():
    print('Hello, world!')

greet()

# Open file
''' 
    mode="
    "r" => read
    "w" => write
    "a" => append
    "b" => binary mode ("rb", "wb")
'''
#lines = ['Fourth line\n', 'Fifth line\n']
#file_object = open(file="test.txt", mode="r")
#lines = file_object.readlines()
#file_object.close()
#print(lines, type(lines))

# we can use this below
with open(file = "test.txt", mode="r") as file:
    content = file.read()
    print(content)

with open('lotm.png', "rb") as image_file:
    image_data = image_file.read()
    print(image_data)

with open('copied_lotm.png','wb') as new_image_file:
    new_image_file.write(image_data)

''' Error handling '''

try:
    result = 10 / 2
except:
    print('Oops!, you cannot divide by zero!')
else:
    print(result)
finally:
    print("hello world")

