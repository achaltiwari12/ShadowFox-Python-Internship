import random
from words import words

# Select random word
secret_word = random.choice(list(words.keys()))
hint = words[secret_word]

display = ["_"] * len(secret_word)

lives = 6

guessed_letters = set()

hangman_stages = [
"""
 +---+
 |   |
     |
     |
     |
     |
=========
""",
"""
 +---+
 |   |
 O   |
     |
     |
     |
=========
""",
"""
 +---+
 |   |
 O   |
 |   |
     |
     |
=========
""",
"""
 +---+
 |   |
 O   |
/|   |
     |
     |
=========
""",
"""
 +---+
 |   |
 O   |
/|\\  |
     |
     |
=========
""",
"""
 +---+
 |   |
 O   |
/|\\  |
/    |
     |
=========
""",
"""
 +---+
 |   |
 O   |
/|\\  |
/ \\  |
     |
=========
"""
]

print("=" * 40)
print("      WELCOME TO HANGMAN")
print("=" * 40)

print("\nHint :", hint)
print("\nWord :", " ".join(display))
print(hangman_stages[0])

while "_" in display and lives > 0:

    guess = input("\nGuess a letter: ").lower()

    # Invalid input
    if len(guess) != 1 or not guess.isalpha():
        print("❌ Please enter only one alphabet.")
        continue

    # Duplicate guess
    if guess in guessed_letters:
        print("⚠️ You already guessed this letter.")
        continue

    guessed_letters.add(guess)

    found = False

    for position in range(len(secret_word)):
        if secret_word[position] == guess:
            display[position] = guess
            found = True

    if not found:
        lives -= 1
        print("\n❌ Wrong Guess!")
    else:
        print("\n✅ Correct Guess!")

    print("\nLives Left :", lives)
    print(hangman_stages[6 - lives])

    print("Current Word :")
    print(" ".join(display))

if "_" not in display:
    print("\n🎉 Congratulations!")
    print("You guessed the word:", secret_word)

else:
    print(hangman_stages[6])
    print("\n💀 Game Over!")
    print("The word was:", secret_word)