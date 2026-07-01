qoute: str = "Hello, world!"
age = 21
print(qoute.upper())
print(qoute.lower())
print(qoute.title())

print(len(qoute))
print(int(age))

#Functions
print("Here is an example function")

def who_am_i():
    name: str = "Heath"
    age: int = 30
    print('IM STK')
    print('My name is ' + name + " and I am " + str(age) + " years old.")
who_am_i()

#Conditonal Statements
def drink(money):
    if money >= 2:
        return "You`ve got yourself a drink!"
    else:
        return "No drink for you!"
print(drink(3))
print(drink(1))

def alcohol(age, money):
    if (age >= 21) and (money >= 5):
        return "We`re getting a drink!"
    elif (age >= 21) and (money < 5):
        return "Come back with sufficient money!"
    elif (age < 21) and (money >= 5):
        return "Nice try, kid"
    else:
        return "You`re too poor and too young"
print(alcohol(22,6))
print(alcohol(22,2))
print(alcohol(18,5))
print(alcohol(18,2))
