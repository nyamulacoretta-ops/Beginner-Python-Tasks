#Building a simple calculator

def add(first_number, second_number):
    return first_number + second_number

def subtract(first_number, second_number):
   return first_number - second_number

def multiply(first_number, second_number):
    return first_number * second_number

def divide(first_number, second_number):
    if first_number and second_number != 0:
        return first_number / second_number
    else:
        print("Zero is not an appropiate value for division")

print("Welcome to the calculator application")
print("This calculator allows yo to enter two values you need for calculation")
value_one = float(input("Enter first value: "))
value_two = float(input("Enter second value: "))

print("Choose one of the following calculations: Add, Subtract, Multiply, Divide")
print("For addition, type 1")
print("For subtraction, type 2")
print("For multiplication, type 3")
print("For division, type 4")

try:
    user_choice = int(input("Enter your choice: "))
except ValueError:
    print("Please enter a valid number")

if user_choice == 1:
    print(add(value_one, value_two))
elif user_choice == 2:
    print(subtract(value_one, value_two))
elif user_choice == 3:
    print(multiply(value_one, value_two))
elif user_choice == 4:
    print(divide(value_one, value_two))
else:
    print("Please enter a valid number")
