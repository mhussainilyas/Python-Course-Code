# =================
#   Pass by Value
# =================

def add_number(x):
    x = x + 1
    print(f"Inside function = {x}")

num = 10
add_number(num)
print(f"Outside function = {num}")

# =====================
#   Pass by Reference
# =====================

def add_item(data_list):
    data_list.append("HSN")
    print(f"Inside function = {data_list}")

my_list = ["Hussain", 21, True]
add_item(my_list)
print(f"Outside function = {my_list}")