from pathlib import Path

file_path = Path("helloWorld.txt")

# ======================================
#   Some useful methods and properties
# ======================================

result = file_path.name
result = file_path.suffix
result = file_path.stem
result = file_path.parent

result = file_path.exists()
result = file_path.is_file()
result = file_path.is_dir()
result = file_path.stat().st_size

# ======================================
#   Joining Paths - use the / operator
# ======================================

data_path = Path("Python Course") / "14 📂 FILE HANDLING" / "01_read_mode.py"

# ==========================
#   Reading/writing a file
# ==========================

# Read from a File
content = Path("01_read_mode.py").read_text()

# Write to a File
file_path.write_text("Pak sar zameen shad bad.\n")

# Append Text to a File
with file_path.open("a") as file:
    file.write("Pakistan zindabad.\n")

print(content)
