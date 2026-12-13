import os

# Check if a file exists
result = os.path.exists("example.txt")
result = os.path.isfile("helloWorld.txt")

# Check if a folder exists
result = os.path.exists("my_folder")
result = os.path.isdir("my_folder")

# Get the size of a file
result = os.path.getsize("text.txt")

# Get the path of a file
result = os.path.join("14 📂 FILE HANDLING", "06_os_module.py")

# Get the absolute path of a file
result = os.path.abspath("06_os_module.py")

# Get the relative path of a file
result = os.path.relpath(
    "14 📂 FILE HANDLING/my_folder/my_sub_folder/my_grand_sub_folder/main.txt",
    "14 📂 FILE HANDLING",
)

# Returns the last part of a path
result = os.path.basename("14 📂 FILE HANDLING/01_read_mode.py")

# Returns the directory name from a given path
result = os.path.dirname("14 📂 FILE HANDLING/01_read_mode.py")

# Splits a path into two parts: directory and filename
result = os.path.split("14 📂 FILE HANDLING/01_read_mode.py")

# Separates the filename and its extension
result = os.path.splitext("01_read_mode.py")

# Returns the file's creation time on Windows
result = os.path.getctime("01_read_mode.py")

# Checks whether two paths refer to the same file
result = os.path.samefile(
    "01_read_mode.py", "E:/Python Course/14 📂 FILE HANDLING/01_read_mode.py"
)

print(result)
