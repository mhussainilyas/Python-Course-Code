sentence = "Welcome to Python programming"

# ==============================
#   Check for single character
# ==============================

print("P" in sentence)
print("e" not in sentence)

# =======================
#   Check for substring
# =======================

print("Python" in sentence)
print("Java" not in sentence)

# ===================================
#   Practical Use: Input Validation
# ===================================

email = input("Enter your email: ")

if "@" in email and "." in email:
    print("Congrates! This is a valid email address")
else:
    print("Invalid email format. Please include '@' and '.'")
