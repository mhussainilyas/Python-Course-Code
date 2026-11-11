name = "Hussain"

# ====================
#   Using a for loop
# ====================

# *** 1st method ***

n = len(name)
for i in range(0, n, 1):
    print(name[i], end=",")

# *** 2nd method ***

for char in name:
    print(char, end=",")

# ======================
#   Using a while loop
# ======================

i = 0
n = len(name)
while i < n:
    print(name[i])
    i += 1

# ====================
#   Using enumerate()
# ====================

for index, char in enumerate(name):
    print(f"character at index {index} is = {char}")

# =======================================
#   Practical Application: Count Vowels
# =======================================

# *** 1st Method ***

sentence = "Welcome to Python programming"
count_vowels = 0

for char in sentence:
    if (
        char == "a"
        or char == "e"
        or char == "i"
        or char == "o"
        or char == "u"
        or char == "A"
        or char == "E"
        or char == "I"
        or char == "O"
        or char == "U"
    ):
        count_vowels += 1

print(f"Total vowel letters are = {count_vowels}")

# *** 2nd Method ***

sentence = "Welcome to Python programming"
vowels = "aeiouAEIOU"
count_vowels = 0

for char in sentence:
    if char in vowels:
        count_vowels += 1

print(f"Total vowel letters are = {count_vowels}")
