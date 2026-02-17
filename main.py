import random
import string

# Ask user for password length
length = int(input("Enter the length of the password: "))

# Create a string with all required characters
lower = string.ascii_lowercase
upper = string.ascii_uppercase
digits = string.digits

all_characters = lower + upper + digits

# Generate random password
password_list = []

for i in range(length):
    random_char = random.choice(all_characters)
    password_list.append(random_char)

# Shuffle the password
random.shuffle(password_list)

# Convert list to string
password = "".join(password_list)

print("Generated Password:", password)
