name = "Hussain"

# *** len(): Get Length ***

print(f"length = {len(name)}")

# *** min() and max() ***
# *** Alphabetical Extremes ***

print(f"minimum character = {min(name)}")
print(f"ASCII code = {ord(min(name))}")

print(f"maximum character = {max(name)}")
print(f"ASCII code = {ord(max(name))}")

# *** sorted(): Sorted Characters ***

print(f"sorted string = {sorted(name)}")
print(f"reverse sorted string = {sorted(name, reverse=True)}")