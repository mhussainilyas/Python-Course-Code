# =====================
#   Problem Statement
# =====================

num_list = [1, 2, 3, 4, 5]

copy_num_list = num_list
copy_num_list.append(100)

print(copy_num_list)
print(num_list)

print(num_list is copy_num_list)
print(num_list == copy_num_list)

# ================
#   Shallow Copy
# ================

# ***** 1st Method *****

num_list = [1, 2, 3]

copy_list = num_list.copy()
copy_list.append(100)

print(copy_list, id(copy_list))
print(num_list, id(num_list))

# ***** 2nd Method *****

import copy

num_list = [1, 2, 3, 4, 5]
copy_list = copy.copy(num_list)
copy_list.append(1000)

print(copy_list, id(copy_list))
print(num_list, id(num_list))

# =============
#   Deep Copy
# =============

import copy

data_list = [1, 2, 3, [4, 5, 6, [7, 8], 9], 10, 11]
copy_list = copy.deepcopy(data_list)

copy_list[3][1] = 500
copy_list[3][3][1] = 888

print(copy_list, id(copy_list))
print(data_list, id(data_list))