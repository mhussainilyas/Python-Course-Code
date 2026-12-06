try:
    num = int(input("Enter a number: "))
except ValueError:
    print("That is not a valid number.")
else:
    print(f"You entered {num}")
