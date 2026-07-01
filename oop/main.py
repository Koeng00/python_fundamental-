"""
    Object-Oriented Programming (OOP) is a
    powerful way to structure your code by
    creating objects that represent real-world things.

    superclass (parent)
    subclass (child)
"""
import string


# Polymorphism = many form
class Instrument:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    name: str = "Koeng"

    def play(self):
        print("Play the instrument.")

class Guitar(Instrument):
    def play(self):
        print("Strum the guitar.")

class Piano(Instrument):
    def play(self):
        print("Piano piano.")

guitar = Guitar("Fender", model="ABC")
piano = Piano("NNN", "MMM")


for instrument in (guitar, piano):
    instrument.play()
    print(instrument.brand, instrument.model)
# Encapsulation
# class Person:
#     def __init__(self, name, age):
#         self.name = name # Public attribute
#         self.__age = age # __age = private field
#
#     def get_age(self):
#         return self.__age
#
#     def set_age(self, age):
#         self.__age = age
#
# person = Person('John', 23)
# print(person.name)
# print(person.get_age())
# print(person.set_age(18))
# print(person.get_age())

# Inheritance
# class Animal:
#     def __init__(self, name):
#         self.name = name
#
#     def speak(self):
#         return f"{self.name} make a sound."
#
# class Dog(Animal):
#     def __init__(self, name, breed):
#         super().__init__(name)
#         self.breed = breed
#
#     # Method Overriding
#     def speak(self):
#         return f"{self.name} is a smart dog."
#
# class Cat(Animal):
#     def __init__(self, name, age):
#         super().__init__(name)
#         self.age = age
#
#     def speak(self):
#         return f"{self.name} is a cat."
#
# my_dog = Dog("Toto","Golden")
# print(my_dog.speak())
# print(my_dog.name)
# print(my_dog.breed)
#
# my_cat = Cat("Tono",2)
# print(my_cat.name)
# print(my_cat.age)
# print(my_cat.speak())

# class Car:
#     # constructor method
#     def __init__(self , make, model, year):
#         self.make = make
#         self.model = model
#         self.year = year
#     def display_info(self):
#         return f"{self.make} {self.model} {self.year}"
#
#
# # Creating objects
# car1 = Car("Toyota", "Corolla", 2020)
# car2 = Car("Mazda", "Ez60", 2020)
# print(car1.display_info())
# print(car2.display_info())
#
# # Attributes
# print(car1.make)
