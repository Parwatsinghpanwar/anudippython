#Que 1. Check Whether a Number Is Even or Odd Using a Ternary Operator

# input user 
num = int(input("Enter a number: "))

# Check even or odd using a ternary operator
result = "Even" if num % 2 == 0 else "Odd"

# Display the result
print(f"{num} is an {result} number.")

print("=============== End Que 1 ===============================================")

#Que 2. Take Two Numbers and Swap Them 

# input  two numbers from the user
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print(f"Before swapping: a = {a}, b = {b}")

# Swap the numbers
a, b = b, a

print(f"After swapping: a = {a}, b = {b}")

print("=============== End Que 2 ===============================================")


# Que 3. Convert Kilometers to Miles 

# input by user 
km = float(input("Enter distance in kilometers: "))

# Conversion factor
conversion_factor = 0.621371

# Calculate miles
miles = km * conversion_factor

# Display the result
print(f"{km} kilometers is equal to {miles:.2f} miles.")

print("=============== End Que 3 ===============================================")


# Que 4  Simple Interest 
# Given values
principal = 200
time = 5
rate = 5

# Calculate Simple Interest
simple_interest = (principal * rate * time) / 100

# Display the result
print("Simple Interest is: Rs.", simple_interest)

print("=============== End Que 4 ===============================================")

