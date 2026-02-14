# question 1
# class bankaccount:
#     def __init__(self, account_number, owner_name, balance):
#         self.account_number = account_number
#         self.balance = balance

#     def deposit(self, amount):
#         self.balance += amount
#         print(f"Deposited {amount}. New balance: {self.balance}")

#     def withdraw(self, amount):
#         if amount > self.balance:
#             print("Insufficient funds")
#         else:
#             self.balance -= amount
#             print(f"Withdrew {amount}. New balance: {self.balance}")
    
#     def check_balance(self):
#         print(f"Current balance: {self.balance}")

# question 2

# class book:
#     def __init__(self, title, author, list_of_reviews):
#         self.title = title
#         self.author = author
#         self.list_of_reviews = list_of_reviews

#     def review(self, review):
#         self.list_of_reviews.append(review)
#         print(f"Added review: {review}")

#     def count_reviews(self):
#         print(f"Total reviews: {len(self.list_of_reviews)}")

#     def display_all_reviews(self):
#         print("Reviews:")
#         for review in self.list_of_reviews:
#             print(f"- {review}")


#  3. Create a class with private attributes _name,_roll_no, and _marks. 
# Provide getter and setter methods with validation (e.g., marks cannot be 
# negative, roll number has to be between 1 &100&name cannot be empty).



# class student:
#     def __init__(self, _name, _roll_no, _marks):
#         self.name = _name
#         self.roll_no = _roll_no
#         self.marks = _marks

#     def get_name(self):
#         return self.name

#     def set_name(self, value):
#         if not value or value.strip() == "":
#             raise ValueError("Name cannot be empty")
#         self.name = value

#     def get_roll_no(self):
#         return self.roll_no

#     def set_roll_no(self, value):
#         if not (1 <= value <= 100):
#             raise ValueError("Roll number must be between 1 and 100")
#         self.roll_no = value

#     def get_marks(self):
#         return self.marks

#     def set_marks(self, value):
#         if value < 0:
#             raise ValueError("Marks cannot be negative")
#         self.marks = value



# FUNCTION OVERLOADING

# question 4 :   Create a class Shape with a method area().
# Create subclasses Circle ,rectangle  , and triangle that override the area() 
# method.

# class Shape:
#     def area(self):
#         raise NotImplementedError("Subclasses must implement this method")

# class Circle(Shape):
#     def __init__(self, radius):
#         self.radius = radius

#     def area(self):
#         return 3.14 * (self.radius ** 2)

# class Rectangle(Shape):
#     def __init__(self, width, height):
#         self.width = width
#         self.height = height

#     def area(self):
#         return self.width * self.height

# class Triangle(Shape):
#     def __init__(self, base, height):
#         self.base = base
#         self.height = height

#     def area(self):
#         return 0.5 * self.base * self.height


# Concept: INHERITANCE

# Q5. Create a base class Vehicle with attributes like brand and model.
# Create two subclasses Car and Bike that add extra attributes - seats (in Car)& 
# engine_cc (in Bike).

# class Vehicle:
#     def __init__(self, brand, model):
#         self.brand = brand
#         self.model = model

# class Car(Vehicle):
#     def __init__(self, brand, model, seats):
#         super().__init__(brand, model)
#         self.seats = seats

# class Bike(Vehicle):
#     def __init__(self, brand, model, engine_cc):
#         super().__init__(brand, model)
#         self.engine_cc = engine_cc


# Concept: Abstraction


# Q6. Create an abstract class Employee with an abstract method 
# calculate_salary().
# Create subclasses Intern, FulltimeEmployee, and ContractEmployee that 
# implement the method differently.

# from abc import ABC, abstractmethod

# class Employee(ABC):
#     def __init__(self, name, hourly_rate):
#         self.name = name
#         self.hourly_rate = hourly_rate
    
#     @abstractmethod
#     def calculate_salary(self):
#         pass

# class Intern(Employee):
#     def __init__(self, name, hourly_rate, hours_worked):
#         super().__init__(name, hourly_rate)
#         self.hours_worked = hours_worked
    
#     def calculate_salary(self):
#         return self.hourly_rate * self.hours_worked

# class FulltimeEmployee(Employee):
#     def __init__(self, name, hourly_rate, annual_salary):
#         super().__init__(name, hourly_rate)
#         self.annual_salary = annual_salary
    
#     def calculate_salary(self):
#         return self.annual_salary / 12

# class ContractEmployee(Employee):
#     def __init__(self, name, hourly_rate, hours_worked, contract_rate):
#         super().__init__(name, hourly_rate)
#         self.hours_worked = hours_worked
#         self.contract_rate = contract_rate
    
#     def calculate_salary(self):
#         return self.contract_rate * self.hours_worked




# Concept: Constructor Overloading (with Default Parameters)


# Q7. Create a class person  that allows the constructor to work with:
# • name only
# • name + age
# • name + age + address
# As direct constructor overloading (multiple constructors) are not allowed but 
# we have to use default parameters to simulate constructor overloading.

# class Person:
#     def __init__(self, name, age=None, address=None):
#         self.name = name
#         self.age = age
#         self.address = address
    
#     def display_info(self):
#         print(f"Name: {self.name}")
#         if self.age is not None:
#             print(f"Age: {self.age}")
#         if self.address is not None:
#             print(f"Address: {self.address}")


# Concept: Instance & Class Attributes 

# Q8. Create a class player  with:
# • a class variable player_count
# • instance variables name and level 
# Track how many players were created

# class Player:
#     player_count = 0
    
#     def __init__(self, name, level):
#         self.name = name
#         self.level = level
#         Player.player_count += 1
    
#     @classmethod
#     def get_player_count(cls):
#         return cls.player_count
    
#     def display_info(self):
#         print(f"Name: {self.name}, Level: {self.level}")
    
#     def __del__(self):
#         Player.player_count -= 1


# Concept: Multiple Inheritance


# Q9. Create the following classes: Herbivore , Carnivore , with some
# attributes & methods. Then create a class Bear that inherits from all the above
# classes to showcase how multiple inheritance works.

# class Herbivore:
#     def __init__(self, name, diet):
#         self.name = name
#         self.diet = diet
    
#     def eat_plants(self):
#         return f"{self.name} is eating plants"
    
#     def graze(self):
#         return f"{self.name} is grazing"


# class Carnivore:
#     def __init__(self, name, prey):
#         self.name = name
#         self.prey = prey
    
#     def hunt(self):
#         return f"{self.name} is hunting {self.prey}"
    
#     def roar(self):
#         return f"{self.name} roars loudly"


# class Bear(Herbivore, Carnivore):
#     def __init__(self, name, diet, prey, fur_color):
#         Herbivore.__init__(self, name, diet)
#         Carnivore.__init__(self, name, prey)
#         self.fur_color = fur_color
    
#     def describe(self):
#         return f"{self.name} is a {self.fur_color} bear that eats {self.diet} and hunts {self.prey}"






