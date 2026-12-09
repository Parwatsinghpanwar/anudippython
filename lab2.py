
#Que 1. Python Program to Check Leap Year 
print("=============== start Que 1 ===============================================")

year = int(input("Enter a year: "))

if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    print(f"{year} is a leap year.")
else:
    print(f"{year} is not a leap year.")

print("=============== End Que 1 ===============================================")


print("=============== start Que 2 ===============================================")

# Que 2. Python Program to Find the Largest Among Three Numbers
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
num3 = int(input("Enter third number: "))

if (num1 >= num2) and (num1 >= num3):
    largest = num1
elif (num2 >= num1) and (num2 >= num3):
    largest = num2
else:
    largest = num3

print("The largest number is:", largest)

print("=============== End Que 2 ===============================================")


print("=============== start Que 3 ===============================================")

# Que 3. Python Program to Check if a Number Is Positive, Negative, or 0
num = int(input("Enter a number: "))

if num > 0:
    print("Positive number")
elif num < 0:
    print("Negative number")
else:
    print("Zero")

print("=============== End Que 3 ===============================================")

print("=============== start Que 4 ===============================================")

product_code = int(input("Enter product code (1: Battery, 2: Key, 3: Electrical): "))
order_amount = float(input("Enter order amount (Rs.): "))

discount = 0

if product_code == 1:
    if order_amount > 1000:
        discount = order_amount * 0.10
elif product_code == 2:
    if order_amount > 100:
        discount = order_amount * 0.05
elif product_code == 3:
    if order_amount > 500:
        discount = order_amount * 0.10
else:
    print("Invalid product code!")

net_amount = order_amount - discount
print(f"Net amount to pay after discount: Rs. {net_amount:.2f}")

print("=============== End Que 4 ===============================================")



print("=============== start Que 5 ===============================================")

distance = float(input("Enter distance traveled (in km): "))

if 1 <= distance <= 50:
    fare = distance * 8
elif 51 <= distance <= 100:
    fare = distance * 10
elif distance > 100:
    fare = distance * 12
else:
    fare = 0
    print("Invalid distance!")

if fare > 0:
    print(f"Total fare is: Rs. {fare:.2f}")


