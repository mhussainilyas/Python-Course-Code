try:
    num = int(input("Enter a number: "))
    result = 100 / num
except ValueError:
    print("Invalid input! Please enter a valid integer.")
except ZeroDivisionError:
    print("Error! Division by zero is not allowed.")
else:
    print(f"The result is: {result:.2f}")
finally:
    print("Execution completed. Thank you for using the program.")
