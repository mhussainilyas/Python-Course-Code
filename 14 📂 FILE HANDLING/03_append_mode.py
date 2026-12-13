# ==============
#   Example 01
# ==============

with open("helloWorld.txt", "a") as file:
    file.write("Hello, World!\n")
    file.write("Goodbye!\n")

# ==============
#   Example 02
# ==============

try:
    with open("helloWorld.txt", "a") as f:
        lines = ["This is 1st line\n", "This is 2nd line\n", "This is 3rd line\n"]
        f.writelines(lines)
except Exception as e:
    print("Error: ", e)
