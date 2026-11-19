# =============
#   Rebinding
# =============

def re_bind_func(data_list):
    data_list = [100, 200, 300]
    print(f"Inside function = {data_list}")

num_list = [1, 2, 3]
re_bind_func(num_list)
print(f"Outside function = {num_list}")

# ============
#   Mutating
# ============

def mutate_func(data_list):
    data_list[0] = "HSN"
    data_list.append(595)
    print(f"Inside function = {data_list}")

num_list = [1, 2, 3]
mutate_func(num_list)
print(f"Outside function = {num_list}")