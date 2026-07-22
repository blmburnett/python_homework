# Task 4
def make_hangman(secret_word):
    guesses = []

    def hangman_closure(letter):
        guesses.append(letter)

        display_word = ""

        for char in secret_word:
            if char in guesses:
                display_word += char
            else:
                display_word += "_"

        print(display_word)

        return "_" not in display_word

    return hangman_closure


# Mainline game
secret_word = input("Enter the secret word: ")

game = make_hangman(secret_word)

completed = False

while not completed:
    guess = input("Guess a letter: ")
    completed = game(guess)

print("You guessed the word!")