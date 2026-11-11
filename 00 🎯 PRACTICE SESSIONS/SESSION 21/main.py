"""
Q103. Take a username as input. Strip any spaces from both sides and check
if the cleaned name starts with a letter (not a digit). Print "Valid" or "Invalid".
"""

# def check_username(name):
#     username = name.strip()
#     if username[0].isdigit():
#         return "Invalid"
#     return "Valid"


# username = input("Enter your username: ")
# result = check_username(username)
# print(result)

"""
Q104. Take a paragraph as input. Print the count of unique words in it (case
insensitive).
"""

# def count_unique_words(para):
#     words = para.split()
#     unique_words = len(set(words))
#     return unique_words


# paragraph = input("Enter a paragraph: ")
# result = count_unique_words(paragraph)
# print(result)

"""
Q105. Write a function is_palindrome(text) that returns True if the given
string is a palindrome (ignoring case and spaces).
"""

# def is_palindrome(text):
#     text = text.lower().replace(" ", "")
#     return text == text[::-1]

# print(is_palindrome("Racecar"))
# print(is_palindrome("Never odd or even"))
# print(is_palindrome("Hussain"))

"""
Q106. Take a sentence as input. Print each word's length next to it. Example:
Python (6) is (2) great (5).
"""

# def print_words_length(text):
#     words = text.split()
#     for word in words:
#         print(f"{word} ({len(word)})", end=" ")

# sentence = input("Enter a sentence: ")
# print_words_length(sentence)

"""
Q107. Take a sentence as input. Reverse the order of words (not the
characters in each word). Example: "Python is fun" → "fun is Python".
"""

# def reverse_words_order(text):
#     words = text.split()
#     reverse_words = words[::-1]
#     reverse_text = " ".join(reverse_words) 
#     return reverse_text
    

# sentence = input("Enter a sentence: ")
# result = reverse_words_order(sentence)
# print(result)

"""
Q108. Take a sentence as input. Capitalize only the first letter of each word
that is longer than 3 characters. Keep the rest as is.
"""

# *** 1st method ***

# def capitalize_sentence(text):
#     words = text.split()
#     for index, word in enumerate(words):
#         if len(word) > 3:
#             words[index] = word.capitalize()
#     return " ".join(words)

# sentence = input("Enter a sentence: ")
# result = capitalize_sentence(sentence)
# print(result)

# *** 2nd method ***

# def capitalize_sentence(text):
#     return " ".join(
#         word.capitalize() if len(word) > 3 else word for word in text.split()
#     )

# sentence = input("Enter a sentence: ")
# result = capitalize_sentence(sentence)
# print(result)

"""
Q109. Take a string as input. Check if it is a valid Indian PAN card number.
Format: 5 uppercase letters + 4 digits + 1 uppercase letter (Total 10
characters). Example: ABCDE1234F.
"""

# def check_pan_card_number(string):
#     if (len(string) == 10 and
#         string[0:5].isupper() and string[0:5].isalpha() and
#         string[5:9].isdigit() and
#         string[9].isupper() and string[9].isalpha()):
#         return "This is valid"
#     return "This is invalid!"

# string_input = input("Enter a string: ")
# result = check_pan_card_number(string_input)
# print(result)

"""
Q110. Write a function most_common_word(text) that returns the word that
appears most frequently in a given paragraph. Ignore case. If multiple
words have the same count, return any one.
"""

# def most_common_word(text):
#     words = text.lower().split()
#     result = max(words, key=lambda x:words.count(x))
#     return result

# sentence = "apple banana apple orange apple grapes banana"
# print(most_common_word(sentence))