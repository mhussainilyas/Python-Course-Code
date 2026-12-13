# =============
#   Method 01
# =============

f = open("helloWorld.txt", "w")
try:
    f.write("Muhammad Hussain\n")
    f.write("Muhammad Suleman\n")
    f.write("Zaryab Haider\n")
except Exception as e:
    print("Error: ", e)
finally:
    f.close()

# =============
#   Method 02
# =============

with open("helloWorld.txt", "w") as f:
    f.write("HSN\n")
    f.write("SLM\n")
    f.write("ZRH\n")

# =======================
#   writelines() method
# =======================

with open("helloWorld.txt", "w") as f:
    lines = ["first line\n", "second line\n", "third line\n"]
    f.writelines(lines)
