import random
import string

WORDLIST_FILENAME = "words.txt"

def load_words():
    print("Loading word list from file...")
    inFile = open(WORDLIST_FILENAME, 'r')
    line = inFile.readline()
    wordlist = line.split()
    print(len(wordlist), "words loaded.")
    return wordlist

def choose_word(wordlist):
    return random.choice(wordlist)

# Load the list of words into the variable wordlist
# so that it can be accessed from anywhere in the program
wordlist = load_words()


# --- Problem 2: Helper Functions ---

def is_word_guessed(secret_word, letters_guessed):
    """
    secret_word: string, the word the user is guessing; assumes all letters are
      lowercase
    letters_guessed: list (of letters), which letters have been guessed so far;
      assumes that all letters are lowercase
    returns: boolean, True if all the letters of secret_word are in letters_guessed;
      False otherwise
    """
    for letter in secret_word:
        if letter not in letters_guessed:
            return False
    return True


def get_guessed_word(secret_word, letters_guessed):
    """
    secret_word: string, the word the user is guessing
    letters_guessed: list (of letters), which letters have been guessed so far
    returns: string, comprised of letters, underscores (_), and spaces that represents
      which letters in secret_word have been guessed so far.
    """
    result = ''
    for letter in secret_word:
        if letter in letters_guessed:
            result += letter
        else:
            result += '_ '
    return result


def get_available_letters(letters_guessed):
    """
    letters_guessed: list (of letters), which letters have been guessed so far
    returns: string (of letters), comprised of letters that represents which letters have not
      yet been guessed.
    """
    available = ''
    for letter in string.ascii_lowercase:
        if letter not in letters_guessed:
            available += letter
    return available


# --- Problem 3: The Game ---

def hangman(secret_word):
    """
    secret_word: string, the secret word to guess.

    Starts up an interactive game of Hangman.
    """
    guesses_remaining = 6
    warnings_remaining = 3
    letters_guessed = []
    vowels = 'aeiou'

    print("Welcome to the game Hangman!")
    print(f"I am thinking of a word that is {len(secret_word)} letters long.")
    print(f"You have {warnings_remaining} warnings left.")

    while guesses_remaining > 0:
        print("-------------")
        print(f"You have {guesses_remaining} guesses left.")
        print(f"Available letters: {get_available_letters(letters_guessed)}")

        guess = input("Please guess a letter: ").lower()

        # Input validation
        if not guess.isalpha():
            if warnings_remaining > 0:
                warnings_remaining -= 1
                print(f"Oops! That is not a valid letter. You have {warnings_remaining} warnings left: {get_guessed_word(secret_word, letters_guessed)}")
            else:
                guesses_remaining -= 1
                print(f"Oops! That is not a valid letter. You have no warnings left so you lose a guess: {get_guessed_word(secret_word, letters_guessed)}")
        elif guess in letters_guessed:
            if warnings_remaining > 0:
                warnings_remaining -= 1
                print(f"Oops! You've already guessed that letter. You now have {warnings_remaining} warnings: {get_guessed_word(secret_word, letters_guessed)}")
            else:
                guesses_remaining -= 1
                print(f"Oops! You've already guessed that letter. You have no warnings left so you lose a guess: {get_guessed_word(secret_word, letters_guessed)}")
        else:
            letters_guessed.append(guess)
            if guess in secret_word:
                print(f"Good guess: {get_guessed_word(secret_word, letters_guessed)}")
            else:
                print(f"Oops! That letter is not in my word: {get_guessed_word(secret_word, letters_guessed)}")
                if guess in vowels:
                    guesses_remaining -= 2
                else:
                    guesses_remaining -= 1

        # Check win condition
        if is_word_guessed(secret_word, letters_guessed):
            print("-------------")
            print("Congratulations, you won!")
            unique_letters = len(set(secret_word))
            score = guesses_remaining * unique_letters
            print(f"Your total score for this game is: {score}")
            return

    # Out of guesses
    print("-------------")
    print(f"Sorry, you ran out of guesses. The word was {secret_word}.")


# --- Problem 4: Hangman with Hints ---

def match_with_gaps(my_word, other_word):
    """
    my_word: string with _ characters, current guess of secret word
    other_word: string, regular English word
    returns: boolean, True if all the actual letters of my_word match the
        corresponding letters of other_word, or the letter is the special symbol
        _ , and my_word and other_word are of the same length;
        False otherwise:
    """
    my_word_stripped = my_word.replace(' ', '')
    if len(my_word_stripped) != len(other_word):
        return False

    for i, char in enumerate(my_word_stripped):
        if char == '_':
            # The hidden letter cannot be one already revealed
            if other_word[i] in my_word_stripped:
                return False
        else:
            if char != other_word[i]:
                return False
    return True


def show_possible_matches(my_word):
    """
    my_word: string with _ characters, current guess of secret word
    returns: nothing, but should print out every word in wordlist that matches my_word
             Keep in mind that in hangman when a letter is guessed, all the positions
             at which that letter occurs in the secret word are revealed.
             Therefore, the hidden letter(_ ) cannot be one of the letters in the word
             that has already been revealed.
    """
    matches = [word for word in wordlist if match_with_gaps(my_word, word)]
    if matches:
        print(' '.join(matches))
    else:
        print("No matches found")


def hangman_with_hints(secret_word):
    """
    secret_word: string, the secret word to guess.

    Starts up an interactive game of Hangman with hints.
    If the user guesses '*', show all possible matches.
    """
    guesses_remaining = 6
    warnings_remaining = 3
    letters_guessed = []
    vowels = 'aeiou'

    print("Welcome to the game Hangman!")
    print(f"I am thinking of a word that is {len(secret_word)} letters long.")
    print(f"You have {warnings_remaining} warnings left.")

    while guesses_remaining > 0:
        print("-------------")
        print(f"You have {guesses_remaining} guesses left.")
        print(f"Available letters: {get_available_letters(letters_guessed)}")

        guess = input("Please guess a letter: ").lower()

        # Hint feature
        if guess == '*':
            print("Possible word matches are:")
            show_possible_matches(get_guessed_word(secret_word, letters_guessed))
            continue

        # Input validation
        if not guess.isalpha():
            if warnings_remaining > 0:
                warnings_remaining -= 1
                print(f"Oops! That is not a valid letter. You have {warnings_remaining} warnings left: {get_guessed_word(secret_word, letters_guessed)}")
            else:
                guesses_remaining -= 1
                print(f"Oops! That is not a valid letter. You have no warnings left so you lose a guess: {get_guessed_word(secret_word, letters_guessed)}")
        elif guess in letters_guessed:
            if warnings_remaining > 0:
                warnings_remaining -= 1
                print(f"Oops! You've already guessed that letter. You now have {warnings_remaining} warnings: {get_guessed_word(secret_word, letters_guessed)}")
            else:
                guesses_remaining -= 1
                print(f"Oops! You've already guessed that letter. You have no warnings left so you lose a guess: {get_guessed_word(secret_word, letters_guessed)}")
        else:
            letters_guessed.append(guess)
            if guess in secret_word:
                print(f"Good guess: {get_guessed_word(secret_word, letters_guessed)}")
            else:
                print(f"Oops! That letter is not in my word: {get_guessed_word(secret_word, letters_guessed)}")
                if guess in vowels:
                    guesses_remaining -= 2
                else:
                    guesses_remaining -= 1

        # Check win condition
        if is_word_guessed(secret_word, letters_guessed):
            print("-------------")
            print("Congratulations, you won!")
            unique_letters = len(set(secret_word))
            score = guesses_remaining * unique_letters
            print(f"Your total score for this game is: {score}")
            return

    # Out of guesses
    print("-------------")
    print(f"Sorry, you ran out of guesses. The word was {secret_word}.")


# --- Main ---

if __name__ == "__main__":
    # To play basic hangman:
    # secret_word = choose_word(wordlist)
    # hangman(secret_word)

    # To play hangman with hints:
    secret_word = choose_word(wordlist)
    hangman_with_hints(secret_word)