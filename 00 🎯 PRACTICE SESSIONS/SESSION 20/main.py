"""
Q97. Take an email as input. Validate that it contains exactly one (@) at-the-rate
and at least one (.) dot. Print "Valid" or "Invalid".
"""

# def check_email(email):
#     if email.count("@") == 1 and "." in email:
#         return "Valid"
#     return "Invalid"


# user_email = input("Enter your email: ")
# result = check_email(user_email)
# print(result)

"""
Q98. Take a phone number as input in the format +92-302-0133320.
Remove all dashes and the country code. Print the cleaned 10-digit number.
"""


# def clean_phone_number(phone):
#     result = phone.replace("+92", "0").replace("-", "")
#     return result


# phone_number = input("Enter Your phone (Like +92-000-0000000): ")
# clean_number = clean_phone_number(phone_number)
# print(clean_number)

"""
Q99. Take a sentence as input. Split it into words and print how many words
start with a vowel.
"""


# def count_vowel_words(text):
#     count_v_words = 0
#     words = text.split()
#     vowels = "aeiouAEIOU"
#     for word in words:
#         if word[0] in vowels:
#             count_v_words += 1
#     return count_v_words


# sentence = input("Enter a sentence: ")
# result = count_vowel_words(sentence)
# print(result)

"""
Q100. Take a list of names as input (comma separated). Split them, sort them
alphabetically, and join them back with " | " as separator.
"""

# name_list = input("Enter list of users separated with (,): ")

# words = name_list.split(",")
# sorted_names = sorted(words)
# sorted_name_list = " | ".join(sorted_names)

# print(sorted_name_list)

"""
Q101. Take a filename as input (like report.pdf). Check if it ends with .pdf,
.docx, or .txt and print the file type.
"""


# def get_file_type(file):
#     if file.endswith(".pdf"):
#         return "This is PDF file"
#     elif file.endswith(".docx"):
#         return "This is DOCUMENT file"
#     elif file.endswith(".txt"):
#         return "This is TEXT file"
#     else:
#         return "Invalid file"


# file_name = input("Enter file name (like report.pdf): ")
# result = get_file_type(file_name)
# print(result)

"""
Q102. Take a sentence as input. Print the longest word in it.
"""

# *** 01 Method ***


# def get_longest_word(text):
#     long_word = ""
#     words = text.split()
#     for word in words:
#         if len(word) >= len(long_word):
#             long_word = word
#     return long_word

# sentence = input("Enter a sentence: ")
# result = get_longest_word(sentence)
# print(result)


# *** 2nd Method ***


# def get_longest_word(text):
#     words = text.split()
#     long_word = max(words, key=lambda x: len(x))
#     return long_word


# sentence = input("Enter a sentence: ")
# result = get_longest_word(sentence)
# print(result)
