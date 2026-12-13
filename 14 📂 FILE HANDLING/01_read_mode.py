f = open("text.txt", "r")
content = f.read(10)
print(content)
content = f.read(20)
print(content)
f.close()

# =============================
#   with open() file handling
# =============================

with open("text.txt", "r") as f:
    content = f.read(10)
    print(content)
    content = f.read(20)
    print(content)

# ======================================
#   readline() and readlines() methods
# ======================================

with open("text.txt", "r") as f:
    content = f.readline()
    print(content.strip())
    content = f.readline()
    print(content.strip())

with open("text.txt", "r") as f:
    content = f.readlines()
    print(content)
    for line in content:
        print(line.strip())

# ========================================
#   Best Way to read a file line by line
# ========================================

try:
    with open("text.txt", "r") as f:
        for line in f:
            print(line.strip())
except FileNotFoundError:
    print("File not found. Please check the file path and name.")
except Exception:
    print("An error occurred while reading the file.")
