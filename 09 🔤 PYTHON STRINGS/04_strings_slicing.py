name = "Hussain"

print(name[0:5])
print(name[2:7])
print(name[:5])
print(name[5:])
print(name[:])

print(name[0:7:2])
print(name[0::2])
print(name[::2])

print(name[6:0:-1])
print(name[6::-1])
print(name[::-1])

# ==========================
#   Practical Applications
# ==========================

email = "hussain@gmail.com"

username = email[: email.index("@")]
domain = email[email.index("@") + 1 :]

print(f"Username is = {username}")
print(f"Domain is = {domain}")
