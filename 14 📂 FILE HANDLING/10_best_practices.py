# ===============================
#   LBYL - Look Before You Leap
# ===============================

from pathlib import Path

file_path = Path("helloWorld.txt")

if file_path.exists():
    with open(file_path, "r") as file:
        content = file.read()
        print(content.strip())
else:
    print(f"{file_path} doesn't exist yet!")


# ====================================================
#   EAFP - Easier to Ask Forgiveness than Permission
# ====================================================

try:
    with open("helloWorld.txt", "r") as file:
        content = file.read()
        print(content)
except (FileNotFoundError, Exception) as e:
    print(f"File Error: {e}")
