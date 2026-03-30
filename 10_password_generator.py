# Random Password Generator
import random
import string

def generate_password(length=12, use_uppercase=True, use_digits=True, use_special=True):
    """Generate a random password"""
    characters = string.ascii_lowercase
    
    if use_uppercase:
        characters += string.ascii_uppercase
    if use_digits:
        characters += string.digits
    if use_special:
        characters += string.punctuation
    
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

def check_password_strength(password):
    """Check password strength"""
    score = 0
    if len(password) >= 8:
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(c in string.punctuation for c in password):
        score += 1
    
    strengths = ['Very Weak', 'Weak', 'Fair', 'Good', 'Strong']
    return strengths[score]

if __name__ == "__main__":
    pwd = generate_password(16)
    print(f"Generated password: {pwd}")
    print(f"Password strength: {check_password_strength(pwd)}")
