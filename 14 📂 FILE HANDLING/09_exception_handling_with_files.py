# =================
#   Common Errors
# =================

# FileNotFoundError
# FileExistsError
# PermissionError
# IsADirectoryError
# UnicodeDecodeError
# UnicodeEncodeError
# etc...

# ==============
#   Example 01
# ==============

try:
    with open("text.txt", "r") as file:
        for line in file:
            print(line.strip())
except FileNotFoundError:
    print("The file 'text.txt' was not found.")
except PermissionError:
    print("You do not have permission to read 'text.txt'.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")

# ==============
#   Example 02
# ==============

try:
    with open("helloWorld.txt", "r") as file:
        for line in file:
            print(line.strip())
except (FileNotFoundError, PermissionError, Exception) as e:
    print(f"An error occurred: {e}")
