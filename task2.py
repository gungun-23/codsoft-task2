import random
import string

user_input = input("Enter the number of characters you want in your password: ")
password_length = int(user_input)

uppercase_letters = string.ascii_uppercase
lowercase_letters = string.ascii_lowercase
digits = string.digits
symbols = string.punctuation

all_characters = ""

for letter in uppercase_letters:
    all_characters = all_characters + letter
for letter in lowercase_letters:
    all_characters = all_characters + letter
for digit in digits:
    all_characters = all_characters + digit
for symbol in symbols:
    all_characters = all_characters + symbol

all_characters_list = []
for char in all_characters:
    all_characters_list.append(char)

generated_password = ""
for i in range(password_length):
    random_index = random.randint(0, len(all_characters_list) - 1)
    random_character = all_characters_list[random_index]
    generated_password = generated_password + random_character

print(generated_password)
