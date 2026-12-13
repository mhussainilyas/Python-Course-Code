# ===================================
#   Exclusive Mode in File Handling
# ===================================
# In Python, exclusive mode is used to create a new file. 
# If the file already exists, it raises a `FileExistsError`. 
# This mode is specified by using the 'x' mode in the `open()` function.

try:
    with open("example.txt", "x") as file:
        file.write("This is created in exclusive mode.\n")
        file.write("This file will not be overwritten if it already exists.\n")
except FileExistsError:
    print("file already exists!")
except Exception:
    print("An error occurred while trying to create the file.")
