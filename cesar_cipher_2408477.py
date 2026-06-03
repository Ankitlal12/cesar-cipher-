#cesar cipher program
#Ankit Lal Shrestha
#2408477
def welcome():
    """ to  display message to the user"""
    print("Welcome to the Caesar Cipher")
    print("This program encrypts and decrypts text with the Caesar Cipher.")


def enter_message():
    """to ask user if the they want to encrypt or decrypt"""
    while True:
        text = input("Would you like to encrypt (e) or decrypt (d)? ").lower()
        if text in ['e', 'd']:
            break
        else:
            print("Invalid text")

    while True:
        message = input("What message would you like to {}? ".format("encrypt" if text == 'e' else 'decrypt')).upper()
        shift_number = int(input("What is the shift number: "))

        if not shift_number.isdigit():
            print("Invalid Shift input. Please enter a numeric value.")
        elif not 0 <= (shift_number) <= 25:
            print("Invalid Shift. Please enter a value between 0 and 25.")
        else:
            break

    return text, message, (shift_number)


def encrypt(message, shift_number):
    """to take the given input and encrypt it"""
    encrypted_message = ""
    for char in message:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            encrypted_message += chr((ord(char) - base + shift_number) % 26 + base)
        else:
            encrypted_message += char
    return encrypted_message


def decrypt(message, shift_number):
    """to take the given input and decrypt it"""
    decrypted_message = ""
    for char in message:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            decrypted_message += chr((ord(char) - base - shift_number) % 26 + base)
        else:
            decrypted_message += char
    return decrypted_message


def is_file(file_name):
    """ to check whether the given file name is valid or not"""
    try:
        open(file_name, 'r')
        return True
    except FileNotFoundError:
        return False


def write_messages(messages):
    """to  write result in a new txt file"""
    with open('result.txt', 'w') as file:
        for message in messages:
            file.write(message.upper() + '\n')
    print("Output written to result.txt")


def process_file(file_name, text):
    """  to process file if user chooses to enter filename for the program
    """
    messages = []
    while True:
        try:
            shift_number = int(input("What is the shift number: "))
            if 0 <= shift_number <= 25:
                break
            else:
                print("Invalid Shift. Please enter a value between 0 and 25.")
        except ValueError:
            print("Invalid Shift input. Please enter a numeric value.")

    with open(file_name, 'r') as file:
        for line in file:
            line = line.strip()
            messages.append(encrypt(line, shift_number) if text == 'e' else decrypt(line, shift_number))
    write_messages(messages)


def message_or_file():
    """  to ask if they want to input text in console or give file name for the program"""
    while True:
        text = input("Would you like to encrypt (e) or decrypt (d)? ").lower()
        if text in ['e', 'd']:
            break
        else:
            print("Invalid text")

    while True:
        source = input("Would you like to read from a file (f) or the console (c)? ").lower()
        if source in ['f', 'c']:
            break
        else:
            print("Invalid Source")

    if source == 'f':
        while True:
            file_name = input("Enter a filename: ")
            if is_file(file_name):
                break
            else:
                print("Invalid Filename")

        return text, None, file_name
    else:
        message = input("What message would you like to {}? ".format("encrypt" if text == 'e' else 'decrypt')).upper()
        return text, message, None


def main():
    welcome()
    while True:
        text, message, file_name = message_or_file()

        if file_name:
            messages = process_file(file_name, text)
        else:
            while True:
                try:
                    shift_number = int(input("What is the shift number: "))
                    if 0 <= shift_number <= 25:
                        break
                    else:
                        print("Invalid Shift. Please enter a value between 0 and 25.")
                except ValueError:
                    print("Invalid Shift input. Please enter a numeric value.")

            messages = [encrypt(message, shift_number)] if text == 'e' else [decrypt(message, shift_number)]
            print('\n'.join(messages).upper())
    

        another_message = input("Would you like to encrypt or decrypt another message? (y/n): ").lower()
        if another_message != 'y' :
            print("Invalid input")
            break
        else:
            print("Thanks for using the program, goodbye!")

main()