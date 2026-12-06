# ==============
#   Example 01
# ==============

try:
    num1 = int(input("Enter 1st number: "))
    num2 = int(input("Enter 2nd number: "))
    print(f"The sum of {num1} and {num2} is = {num1 + num2}")
except Exception as e:
    print(f"Error type: {type(e).__name__}")
    print(f"An error occurred: {e}")

# ==============
#   Example 02
# ==============

try:
    num = int(input("Enter a number: "))
    print(f"square of {num} is = {num ** 2}")
except ValueError as e:
    print(f"Error type: {type(e).__name__}")
    print(f"An error occurred: {e}")
