import requests

# Download a web page
response = requests.get("https://api.github.com")
print(response.status_code)  # Should print 200

# f string formatting allows to embed expressions directly inside string
name = "Dave"
string = "hello,{name}"
string = f"Hello, {name}"
string

# String Methods are ways you can define how string get printed
# --- 1. Change cases
print(string.upper()) #HELLO, DAVE
print(string.lower()) #hello,dave
print(string.title()) #Hello, Dave

# --- 2. Cleaning strings
messy = "    hello, world!   "
print(messy.strip( )) #Remove whitespaces from both ends

price="$19.90"
print(price.strip("$")) #Remove $ sign

# --- 3. Finding and replacing
sentence = "I love Python"
sentence
# ------ 3a. Check if something exists
print("Python" in sentence) #True
print("Java" in sentence) #False
print(sentence.startswith("I")) #True
print(sentence.endswith("A")) #False

# ------ 3b. Find position
print(sentence.find("Python")) # 7 (first occurence)
print(sentence.count("o")) # 2 (number of times occurs)

# ------ 3c. Replace
new_sentence = sentence.replace("Python", "Java")
print(new_sentence)

# Basic if statements 
age = 18

if age >= 18:
    print("You can vote!")
    print("You are an adult!")
# -- in this example, Python check if age value is greater than a set value (18),
# if that condition is met, print two statements.

# If-else statements - Handles boolean conditions
temperature = 0.8

if temperature > 0.5:
    print("Model operates in creative ends")
else:
    print("Model operates in logical ends")
# -- This is set to check whether a AI model operates in creative vs. logical modes.
# Python checks the input against set value (0.5 as the threshold in this case),
# if the input is greater than 0.5, it prints creative, else logical.

# If-elif-else statments - check for multiple conditions
# Example: For a video algorithm, we want to determine whether we should recommend a video 
# based on the seconds they stayed on the previous same type videos. 
# If, stay_seconds<3, we do not recommend,
# If, 3<=stay_seconds<5, we recommend with low condfidence,
# If, stay_seconds greater than 5, we recommend with high confidence

stay_seconds = 2
if stay_seconds < 3:
    print("Skip")

elif 3 <= stay_seconds < 5:
    print("Recommend with low confidence")

else:
    print("Recommend with high confidence")

# Practice - You are writing a program logic for a job application portal.
# The requirement is all candidates must be at least 18 years old. If the age
# input is anything less than 18, the program should print "You are not eligible 
#  to apply". If they are over 18, they need to have at least 2 years of experience.

age = 17
exp = 2

if age < 18:
    print("You are not eligible to apply")
elif age >=18 and exp >=2:
    print("proceed")
elif age >=18 and exp <2:
    print("You are not eligible to apply")

# Practice - Now you need to determine the bonus for a sales team.
# The rule is if the EE made more than $1000 and are employed for over
# 12 months, they will get a bonus of 10% of their salary as the bonus.
# If they made less than $1000 but employed for over 12 months, they will get
# a small incentive of 5% of their salary. Regardless of how much they made,
# if they are not employed for over 12 months, they will not get any bonus.

EE_num = "EE0001"
salary = 5000
sales = 1500
months_emp = 13

if months_emp >= 12:
    if sales >=1000:
        bonus = salary * 0.10
        print(f"{EE_num} gets a bonus of ${bonus}")
    elif sales < 1000:
        bonus = salary * 0.05
        print(f"{EE_num} gets a bonus of ${bonus}")
    else:
        print(f"{EE_num} is not qualified to receive a bonus this year")

# Loop is an imp concept in Python because it can prevent you from lots of tedious repetitons. 
# --- 1. For loop - used to iterate over a sequence 
for i in range (5):
    print(i) # prints frrom 0 all the way to the # before ending pt (5)

for i in range (1,10,2):
    print(i) # print from srt pt 1 to one # before stp pt with a step rate of 2

name = "Python"
for letter in name:
    print(letter) # print out each letter in this string

colors = {"Red","Green", "Blue","Purple", "Yellow"}
for color in colors:
    print(f"like {color}")

# --- 2. While loop - loop continues until a certain condition is met
count = 0 
while count < 5: 
    print (f"Count is {count}")
    count = count + 1

# Data type - multiple values

# --- 1. [Lists]: a ordered collection of all kinds of datatypes like a grocery list inside [ ]
list = ["Alice", True, 28, "has_lemon"]
list
# Each item in this list has a #ed index starting from 0. You can extract any value with the index
name = list[0]
name
# We can do operations like add/minus, etc on it; also replace any item with index
list[0]="Bob"
list
# Also stack
list.append("Alice")
list
# Then remove
list.remove("Alice")
list
# also count, sort, reverse, copy, etc

# --- 2. Dictionary 
# Similiar to list, dictionary can also store a collection onf information, however
# the difference is dict stores in {} instead of [] - you retrieve information via []
# Dict stores data in key-value pairs just like what real dict do - you define each varaibele

dict = {}

person_dict = {
    "name": "Alice",
    "age": 30,
    "city": "New York"
}

print(person_dict["name"])
print(person_dict['age'])

# or you can also create dict with 
scores_dict = dict(match=95, eng=87, science=92)

# dict methods
person_dict["age"]=31
person_dict["email"]="xxxx@gmail.com" #Add new
del person_dict["age"]

print(person_dict.keys())
print(person_dict.values())

if "name" in person_dict:
    print("Y")

person_dict.update({"age":30,"job":"Eng"})

# {Dict : dict}
# Dictionary of dictionaries
students = {
    "alice": {"age": 20, "grade": "A"},
    "bob": {"age": 21, "grade": "B"},
    "charlie": {"age": 19, "grade": "A"}
}

# Access nested data
print(students["alice"]["grade"])  # "A"

# --- 3. (Tuples) - Immutable sequence
colors = ("R", "G", "B") # also works w/o ()
print(colors[0])
print(colors[-2])
single = (43,) # BUT NOT Without the coma - it would just be a variable named single

# --- 4. {Sets} - unique vlaue collection (auto remove dups)
scores = {5,2,7,9,0,7}
print(scores)

scores.remove(min(scores))
print(scores)
scores.discard(2)

# User case - check memebership
# If Alice is allowed user

allowed = {"alice","bob"}
if "alice" in allowed:
    print("Access granted")

# Functions - every function starts with def
def greet():
    print("Hello")

greet()

def check_weather():
    temp=16
    if temp>25:
        print("Its hot")
    else:
        print("not hot")

check_weather()

# Parameter
def greet(name):
    print(f"Hello, {name}")

greet(name="Dave")
greet("Dave")

# You can define function with multiple parameters - it assumes the defined order if not specified, 
# while can also be altered
def greet(first_name, last_name):
    print(f"Hello, {first_name}, {last_name}")

greet("Solane", "Zhu") # Python print greet, whatever in first parameter, whatever in second parameter

# You can also do
greet(last_name="Z", first_name="Solane") # it will alter to the correct order

# Setting default value
def greet(first_name="Doe",last_name="Dave"):
    print(f"Hello, {first_name} {last_name}")

greet()
greet("not Doe")

# Global vs. local variable
def cal_total(price, tax_rate, discount):
    tax = price * tax_rate
    final_price = price + tax - discount
    print(f"Total: ${final_price}")

cal_total(10, 0.2, 3)

def sim_cal(price, tax_rate, discount):
    final_price = price*(1+tax_rate)-discount
    print(f"Final Price: {final_price}")

sim_cal(10,0.2,3)

# Set default
def cal_total(price):

    #Default values
    tax_rate = 0.08
    discount = 10

    # Calculation
    tax = price * tax_rate
    final_price = price + tax - discount

    print(f"Total: {final_price}")

cal_total(100)

# Return values - different from having print() in a function, return has memory you can retrieve for next use

def add_price(a, b):
    print(a + b)

add_price(5, 7)

# vs. 

def add_price(a, b):
    return a + b

result = add_price(5, 3)
print(f"The result is {result}")

def cal_area (w, h):
    area = w * h
    return area

cal_area(5,5)
print(f"The room size is {cal_area}")

# Multiple vaue

def simple_function():
    numbers = [1, 2, 3, 4, 5]
    first_number = numbers[0]
    last_number = numbers[-1]
    return first_number, last_number

simple_function()
first_number, last_number = simple_function()
print(first_number)

# difference between import vs from ... import
import math
math.sqrt(16) # must specify math. before call function

from math import sqrt 
sqrt(16) # already told which toolbox to pull the tool from

# Class is the ultimate way to organize Python code
# Python is OOP (Object-oriented programming) which is a way to organize code
# by grouping related data and functions together. 
# Instead of having separate variables and functions scattered around, 
# you bundle them in objects.

class Dog:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed

class Cat:
    def __init__(self, name, color):
        self.name = name
        self.color = color

jerry = Dog(name = "Jerry", breed = "Labrador")

jerry.name
jerry.breed

Mochi = Cat(name = "Mochi", color = "gray and white")
Mochi.color

# Common use is to create class around an API Config
# Class is the blueprint below
class APIConfig:
    def __init__(self, api_key, model = "gpt-3.5-turbo", max_tokens=100):
        self.api_key = self.api_key
        self.model = model
        self.max_tokens = max_tokens
        self.base_url = "https://api.openai.com/v1"

# Create different configuration - Instances
dev_config = APIConfig("sk-dev-key", max_tokens=50)
prod_config = APIConfig(api_key="sk-prod-key", model="gpt-4", max_tokens=1000)

print(dev_config.model)

# You can also add methons into class
class DataValidator:
    def __init__(self):
        self.errors = []
    
    def validate_email(self, email):
        if "@" not in email:
            self.errors.append(f"Invalid email: {email}")
            return False
        return True
    
    def validate_age(self, age):
        if age < 0 or age > 150:
            self.errors.append(f"Invalid age: {age}")
            return False
        return True
    
    def get_errors(self):
        return self.errors

# Use the validator
validator = DataValidator()

# Notice: we don't pass self, just the email
validator.validate_email(email="bad-email")
validator.validate_age(age=200)

# Or using positional arguments
validator.validate_email("another-bad-email")
validator.validate_age(150)

print(validator.get_errors())
# ['Invalid email: bad-email', 'Invalid age: 200', 'Invalid email: another-bad-email']

# Ez example
class Dog:
    def __init__(self, name):
        self.name = name

    def bark(self): # no __init__ before defining methods
        print("Bark!!")

Jerry = Dog(name = "Jerry")
Jerry.name
Jerry.bark()

