import random

# ============================
#   Methods of Random Module
# ============================

# 1. random()
print("Random Float:", random.random())

# 2. randint()
print("Random Integer:", random.randint(1, 100))

# 3. randrange()
print("Random Range:", random.randrange(1, 10))

# 4. uniform()
print("Random Decimal:", random.uniform(1, 10))

# 5. choice()
names = ["Ali", "Ahmed", "Hassan", "Usman"]
print("Random Name:", random.choice(names))

# 6. choices()
print("Multiple Random Names:", random.choices(names, k=3))

# 7. sample()
print("Unique Random Names:", random.sample(names, k=2))

# 8. shuffle()
numbers = [1, 2, 3, 4, 5]
random.shuffle(numbers)
print("Shuffled List:", numbers)

# 9. seed()
random.seed(5)
print("Seed Example:", random.randint(1, 100))

# 10. getrandbits()
print("Random Bits:", random.getrandbits(8))
