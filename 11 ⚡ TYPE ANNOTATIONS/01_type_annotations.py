# ====================
#   Basic Type Hints
# ====================

# ***** Example 01 *****


def add_numbers(x: int, y: int) -> int:
    return x + y


result = add_numbers(10, 20)
print(f"sum is = {result}")

# ***** Example 02 *****


def show_user_detail(name: str, age: int, adult: bool) -> None:
    print(f"name is = {name}")
    print(f"is adult = {adult}")
    print(f"age is = {age}")


show_user_detail("Hussain", 21, True)

# ========================
#   Variable Annotations
# ========================

name: str = "Hussain"
age: int = 21
is_student: bool = True
height: float = 5.7

score: int
score = 98

print(f"score is = {score}")

# ============================================
#   Collection Types: List, Dict, Tuple, Set
# ============================================


# ***** List *****


def get_maximum(data_list: list[int]) -> int:
    return max(data_list)


result = get_maximum([18, 71, 53, 64, 73, 84])
print(f"maximum is = {result}")


def get_numbers(data_list: list[int | str]):
    return data_list


result = get_numbers([18, 71, 53, 64, 73, "84"])
print(f"maximum is = {result}")


# ***** Dict *****


def get_user_data(data: dict[str, int | str | bool]) -> dict[str, int | str | bool]:
    return data


result = get_user_data({"name": "Hussain", "age": 21, "is_student": True})
print(f"user details = {result}")


# ***** Tuple *****


def get_coords(data: tuple[int, int]) -> tuple[int, int]:
    return data


result = get_coords((10, 20))
print(f"coordinates = {result}")


# ***** Sets *****


def get_languages(lang: set[str]) -> set[str]:
    return lang


result = get_languages({"Python", "JavaScript", "HTML"})
print(f"courses = {result}")


# ======================
#   Optional and Union
# ======================


# ***** Optional *****


from typing import Optional


def find_user(user_id: int) -> Optional[str]:
    if user_id == 1:
        return "Hussain"
    return None


print(find_user(1))
print(find_user(2))


# ***** Union *****


from typing import Union


def alpha(value: Union[int, str]) -> int:
    return int(value)


print(alpha("595"))
print(alpha(126177))
