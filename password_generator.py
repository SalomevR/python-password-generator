import random
import string

def password_length():

    while True:

        length_choice = input('How long should your password be? Please use numbers only: ')
    
        if length_choice.isdigit():
            return int(length_choice)

        print('Please use numbers only.')

print('Password Generator\n')

letters = list(string.ascii_lowercase + string.ascii_uppercase)
numbers = list(string.digits)
symbols = list(string.punctuation)
all_characters = letters + numbers + symbols
password = ''
choice = password_length()

for position in range(choice):
    
    character = random.choice(all_characters)
    password += character
  
print(f'Your password is: {password}')

input('Press Enter to exit')
