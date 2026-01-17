# Example Python Code - Test the Universal Code Explainer

# Variable assignment
name = "Alice"
age = 25

# For loop with range
for i in range(5):
    print(i)

# While loop
count = 0
while count < 3:
    print(count)
    count = count + 1

# If statement
if age > 18:
    print("Adult")
elif age > 12:
    print("Teenager")
else:
    print("Child")

# Function definition
def greet(person_name):
    return "Hello, " + person_name

# Function call
message = greet("Bob")
print(message)

# Try/except
try:
    result = 10 / 2
except ZeroDivisionError:
    print("Cannot divide by zero!")

# Class definition
class Dog:
    def __init__(self, name):
        self.name = name
    
    def bark(self):
        print("Woof!")

# Import
import os
from math import sqrt
