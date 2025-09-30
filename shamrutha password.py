import random
import string

def generate_password(length=12, use_letters=True, use_digits=True, use_symbols=True):
    
    letters = string.ascii_letters
    digits = string.digits
    symbols = string.punctuation

    
    character_pool = ""
    if use_letters:
        character_pool += letters
    if use_digits:
        character_pool += digits
    if use_symbols:
        character_pool += symbols

    if not character_pool:
        return "Error: No character sets selected!"

    
    password = ''.join(random.choice(character_pool) for _ in range(length))
    return password



print("🔑 Random Password Generator 🔑")

try:
    length = int(input("Enter password length: "))
except ValueError:
    print("Invalid input! Using default length 12.")
    length = 12

use_letters = input("Include letters? (y/n): ").lower() == 'y'
use_digits = input("Include digits? (y/n): ").lower() == 'y'
use_symbols = input("Include symbols? (y/n): ").lower() == 'y'

password = generate_password(length, use_letters, use_digits, use_symbols)
print(f"\nYour generated password is: {password}")