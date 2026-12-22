
#Que 1 :- Write a Python program to handle a ZeroDivisionError exception when dividing a number by zero.
 print(" first Que is ")
class Division:
    def divide(self):
        try:
            a = int(input("Enter first number: "))
            b = int(input("Enter second number: "))
            print("Result:", a / b)
        except ZeroDivisionError:
            print("Error: Cannot divide by zero.")

obj1 = Division()
obj1.divide()




#Que 2 :- Write a Python program that prompts the user to input an integer and raises a ValueError exception if the input is not a valid integer.
print("second que is ")
class IntegerCheck:
    def get_integer(self):
        try:
            num = int(input("Enter an integer: "))
            print("You entered:", num)
        except ValueError:
            print("Error: Please enter a valid integer.")

obj2 = IntegerCheck()
obj2.get_integer()



#Que 3 :-Write a Python program that opens a file and handles a FileNotFoundError exception if the file does not exist.
print("third Que is ")
class FileReader:
    def read_file(self):
        try:
            file = open("sample.txt", "r")
            print(file.read())
            file.close()
        except FileNotFoundError:
            print("Error: File does not exist.")

obj3 = FileReader()
obj3.read_file()


#que 4 :- Write a Python program that prompts the user to input two numbers and raises a TypeError exception if the inputs are not numerical
print("last Que is ")
class NumberCheck:
    def add_numbers(self):
        try:
            a = input("Enter first number: ")
            b = input("Enter second number: ")

            if a.isdigit() and b.isdigit():
                print("Sum:", int(a) + int(b))
            else:
                raise TypeError("Inputs must be numbers.")

        except TypeError as e:
            print("Error:", e)

obj4 = NumberCheck()
obj4.add_numbers()

