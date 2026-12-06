def check_age():
    try:
        age = int(input("Enter your age: "))
        if age < 0:
            print("Age cannot be negative.")
        elif age > 120:
            print("Age cannot be greater than 120.")
        else:
            print(f"Your age is: {age}")
    except ValueError as e:
        print(f"Inside function error: {e}")
        raise  # Re-raise the exception to be handled by the caller
    except Exception as e:
        print(f"Inside function unexpected error: {e}")
        raise  # Re-raise the exception to be handled by the caller


try:
    check_age()
except Exception as e:
    print(f"Outside function error: {e}")
else:
    print("Age input was successful.")
