import math

try:
    number = float(input("Enter a number: "))
    print(f"Square root: {math.sqrt(number)}")
    print(f"Logarithm: {math.log(number)}")
    print(f"Sine: {math.sin(number)}")
except ValueError:
    print("Invalid input. Please enter a valid number.")