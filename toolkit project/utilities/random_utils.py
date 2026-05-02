import random
import string

def generate_otp():
    return random.randint(100000, 999999)

def strong_password(length=10):
    chars = string.ascii_letters + string.digits + "!@#$%"
    password = ''.join(random.choice(chars) for _ in range(length))
    return password