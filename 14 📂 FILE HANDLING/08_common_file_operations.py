import os
from pathlib import Path

# ==========
#   Create
# ==========

# create a new file
Path("new_file.txt").touch()

# create a new folder
os.mkdir("new_folder")
Path("new_folder1").mkdir()

# ==========
#   Delete
# ==========

# delete an existing file
os.remove("new_file.txt")
Path("new_file.txt").unlink()

# ==========
#   Rename
# ==========

# rename an existing file
os.rename("text.txt", "new_text.txt")
Path("new_text.txt").rename("text.txt")

# ========
#   List
# ========

# using os module
for file in os.listdir("."):
    print(file)

# using pathlib module
for file in Path(".").iterdir():
    print(file)

# using pathlib module with absolute path
for file in Path("E:/Python Course/").iterdir():
    print(file)
