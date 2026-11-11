name = "Hussain"

# =====================================
#   This will CRASH with a TypeError!
# =====================================

name[0] = "J"  # TypeError!

# ========================================
#   The correct way: create a new string
# ========================================

name = "J" + name[1:]
print(name)
