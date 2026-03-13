import random
import string

def generate_password(length, upper, digits, symbols):

    characters = ""

    if not upper:
        characters += string.ascii_lowercase

    if upper:
        characters += string.ascii_uppercase

    if digits:
        characters += string.digits

    if symbols:
        characters += string.punctuation

    if characters == "":
        characters = string.ascii_lowercase

    password = ''.join(random.choice(characters) for _ in range(length))

    return password