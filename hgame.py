import random

words = ["apple", "banana", "grape", "mango", "peach"]
word = random.choice(words)

guessed = []
tries = 6

while tries > 0:
    display = ""
    for letter in word:
        if letter in guessed:
            display += letter
        else:
            display += "_"

    print("Word:", display)
    
    if display == word:
        print("🎉 You Won!")
        break

    guess = input("Guess a letter: ")

    if guess in guessed:
        print("Already guessed!")
    elif guess in word:
        guessed.append(guess)
    else:
        tries -= 1
        print("Wrong! Tries left:", tries)

if tries == 0:
    print("😢 You Lost! Word was:", word)