# ==============
#   Example 01
# ==============

try:
    age = int(input("Enter your age: "))
    print(f"You'll be {age + 1} next year")
except ValueError:
    print("Please! enter a valid number.")

# ==============
#   Example 02
# ==============

try:
    num1 = int(input("Enter 1st number: "))
    num2 = int(input("Enter 2nd number: "))
    print(f"{num1} / {num2} = {(num1/num2):.2f}")
except ZeroDivisionError:
    print("Can't divide by zero, 2nd number must be non-zero")
except ValueError:
    print("Please enter proper integers")
except:
    print("Some error occurred!")

# ==============
#   Example 03
# ==============

try:
    num = int(input("Enter a number: "))
    result = 100 / num
except (ValueError, ZeroDivisionError):
    print("Invalid input! Please enter a non-zero integer.")
