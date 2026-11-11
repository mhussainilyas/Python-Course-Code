# ===================
#   Case Conversion
# ===================

text = "HYE! Muhammad Hussain"

new_text = text.upper()
new_text = text.lower()
new_text = text.title()
new_text = text.capitalize()
new_text = text.swapcase()

print(f"case conversion = {new_text}")

# ====================
#   Checking Content
# ====================

filename = "report_2024.pdf"

is_valid = filename.isalpha()
is_valid = filename.isdigit()
is_valid = filename.isalnum()
is_valid = filename.isspace()
is_valid = filename.startswith("report")
is_valid = filename.endswith(".pdf")

print(f"checking content = {is_valid}")

# ===========================
#   Searching and Replacing
# ===========================

name = "Muhammad Hussain Ilyas"

result = name.count("a")
result = name.count("sa")

result = name.find("a")
result = name.find("Hus")
result = name.find("hus")

result = name.index("s")
result = name.index("Hus")
# result = name.index("hus")  # ValueError

result = name.replace("a", "A")
result = name.replace("a", "A", 1)
result = name.replace("a", "A", 2)
result = name.replace("Hus", "Jav")

print(f"searching and replacing = {result}")

# =========================
#   Splitting and Joining
# =========================

# *** split(): Break String into List ***

sentence = "Python is fun and powerful"

words = sentence.split()
words = sentence.split(" ")

result = sentence.split("n")
result = sentence.split("is")

print(result)

# *** join(): Combine List into String ***

words = ["Python", "is", "fun"]

sentence = "".join(words)
sentence = " ".join(words)
sentence = ",".join(words)
sentence = "-".join(words)
sentence = "AND".join(words)

print(sentence)

my_list = ["H", "u", "s", "s", "a", "i", "n", 7]
result = "".join(str(char) for char in my_list)
print(result)

# ==============================
#   remove unwanted whitespace
# ==============================

text = " Hello World "

result = text.strip()
result = text.lstrip()
result = text.rstrip()

print(f"remove unwanted whitespace = {result}")

url = "https://www.codeanddebug.com/"
result = url.strip("https:/")
print(f"Domain = {result}")
