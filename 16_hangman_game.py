# Hangman Game
import random

def hangman():
    """Play hangman game"""
    words = ['python', 'javascript', 'programming', 'computer', 'algorithm', 'database']
    word = random.choice(words)
    guessed = set()
    attempts = 6
    correct_letters = set()
    
    print("Welcome to Hangman!")
    print(f"Word length: {len(word)}")
    
    while attempts > 0:
        # Display current state
        display = ''.join(char if char in correct_letters else '_' for char in word)
        print(f"\nWord: {display}")
        print(f"Attempts remaining: {attempts}")
        print(f"Guessed letters: {', '.join(sorted(guessed))}")
        
        # Get guess
        guess = input("Guess a letter: ").lower()
        
        if guess in guessed:
            print("Already guessed that letter!")
            continue
        
        guessed.add(guess)
        
        if guess in word:
            correct_letters.add(guess)
            if all(char in correct_letters for char in word):
                print(f"\nYou won! The word is: {word}")
                return
        else:
            attempts -= 1
            print("Wrong guess!")
    
    print(f"\nGame Over! The word was: {word}")

if __name__ == "__main__":
    hangman()
