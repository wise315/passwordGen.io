import random
import string

# 1. Ask the user for their requirements
num_password = int(input("How many passwords do you want to generate? "))
password_length = int(input("How many characters should each password have? "))

# 2. Create the master list of all possible characters
# This combines "abc...XYZ", "0123456789", and "!@#..." into one massive string

all_characters = string.ascii_letters + string.digits + string.punctuation

print(f"\n--- Generating {num_password} Passwords ---")

# 3. The Outer Loop: Controls HOW MANY passwords we make
for i in range(num_password):
    new_password = ""
    
    # 4. The Inner Loop: Controls HOW LONG the password is
    for _ in range(password_length):
    # Pick one random character from our massive string
         random_char = random.choice(all_characters)
         # Add it to the end of our growing password
         new_password += random_char
    
    # 5. Print the finished password and loop back to make the next one!
    print(f"Password {i+1}: {new_password}")