"""The Bagels Game, author: User9290, based on Al Sweigart's book "Big Book Of Small Python Projects."
A logic deduction game, where you have to guess the number based on clues."""

import random

NUM_DIGITS = 3 #Difficulty is already there,
MAX_GUESSES = 10 #But maybe I will make these variables as changable as I can?
LANGUAGE = 0

def getSecretNum():
    """Returns a number made up of as many random, unique digits as the value of NUM_DIGITS."""
    numbers = list('0123456789') #Make a list of digits from 0 to 9.
    random.shuffle(numbers) #Set them in a random order.

    #Add more digits to the secret number.
    secretNum = ''
    for i in range(NUM_DIGITS):
        secretNum += str(numbers[i])
    return secretNum

def getClues(guess, secretNum):
    """Returns a string of Pico, Fermi, Bagels for a given guess
    or information about a win."""
    if guess == secretNum:
        return WIN

    clues = []

    for i in range(len(guess)):
        if guess[i] == secretNum[i]:
            #The correct number in a right place.
            clues.append(FERMI)
        elif guess[i] in secretNum:
            #The right number in the wrong place.
            clues.append(PICO)
    if len(clues) == 0:
        return BAGELS #No correct digits.
    else:
        #Arrange the clues in alphabetical order,
        #so that their order wouldn't reveal too much information.
        clues.sort()
        #Combine all the hints into a single string.
        return " ".join(clues)

def main():
    global START, NUMBER_TEXT, GUESS_TEXT, ATTEMPT_TEXT, TRIES_FAIL, SECRET_NUM_REVEAL, PLAY_AGAIN, THANKS, WIN, FERMI, PICO, BAGELS, Y, DIFF_TEXT, DIFFICULTY, NUM_DIGITS, MAX_GUESSES
    print("Select a language:")
    print("1 - English")
    print("2 - Polski")
    choice = input("> ").strip()

    if choice == "2":
        LANGUAGE = "pl"
    else:
        LANGUAGE = "en"

    if LANGUAGE == "pl":
        START = """Bajgle, logiczna gra na dedukcję.
Autor: User9290, modyfikujący kod z książki Ala Sweigarta "Wielka Księga Małych Projektów w Pythonie"

Myślę o {}- cyfrowej liczbie, w której nie powtarza się żadna cyfra.
Spróbuj ją odgadnąć. Po każdej próbie, dam ci podpowiedzi. Oto ich lista:
Kiedy mówię:    To znaczy:
    Piko        Jedna cyfra jest poprawna, ale jest w złej pozycji.
    Fermi       Jedna cyfra jest poprawna i w poprawnej pozycji.
    Bajgle      Żadna cyfra nie jest poprawna.
Na przykład, jeżeli tajemna liczba to 248 a zgadniesz 843,
 to wskazówka będzie brzmieć Fermi Piko."""
        NUMBER_TEXT = "Pomyślałem liczbę."
        GUESS_TEXT = "Masz {} prób, by odgadnąć, jaka to liczba."
        ATTEMPT_TEXT = "Próba #{}: "
        TRIES_FAIL = "Skończyły ci się próby."
        SECRET_NUM_REVEAL = "Poprawna odpowiedź to: {}."
        PLAY_AGAIN = "Czy chcesz zagrać jeszcze raz? (tak lub nie)"
        THANKS = "Dziękuję za grę!"
        WIN = "Udało ci się!"
        FERMI = "Fermi"
        PICO = "Piko"
        BAGELS = "Bajgle"
        Y = "t"
        DIFF_TEXT = """Wybierz poziom trudności:
1 - Łatwy - 3 cyfry, 15 prób
2 - Normalny - 3 cyfry, 10 prób
3 - Trudny - 4 cyfry, 10 prób"""
    else:
        START = """The Bagels Game, logic deduction game.
Author: User9290, modifying project from Al Sweigart's book "Big Book Of Small Python Projects"

I think about {}-digit number, and in this number no digit repeats.
Try to guess it. After each guess, I will give you clues. Here are the list of every clue you get.
When I say:      That means:
    Pico         One digit is correct, but is in the wrong position.
    Fermi        One digit is correct, and is in the right position.
    Bagels       No digit is correct.
    
For example, if the secret number is 248, and you will guess 843,
clue will be Fermi Pico."""
        NUMBER_TEXT = "I had thought up a number."
        GUESS_TEXT = "You have {} tries to guess what number it is."
        ATTEMPT_TEXT = "Attempt #{}: "
        TRIES_FAIL = "You've used all your tries."
        SECRET_NUM_REVEAL = "The correct answer is: {}."
        PLAY_AGAIN = "Do you want to play again? (yes or no)"
        THANKS = "Thanks for playing!"
        WIN = "You did it!"
        FERMI = "Fermi"
        PICO = "Pico"
        BAGELS = "Bagels"
        Y = "y"
        DIFF_TEXT = """Choose the difficulty:
1 - Easy - 3 digits, 15 tries
2 - Normal - 3 digits, 10 tries
3 - Hard - 4 digits, 10 tries"""

    print(DIFF_TEXT)
    DIFFICULTY = input("> ").strip()

    if DIFFICULTY == "1":
        NUM_DIGITS = 3
        MAX_GUESSES = 15
    elif DIFFICULTY == "2":
        NUM_DIGITS = 3
        MAX_GUESSES = 10
    else:
        NUM_DIGITS = 4
        MAX_GUESSES = 10

    print(START.format(NUM_DIGITS))

    while True: #Main loop.
        #This variable stores the number, that player has to guess:
        secretNum = getSecretNum()
        print(NUMBER_TEXT)
        print(GUESS_TEXT.format(MAX_GUESSES))

        numGuesses = 1
        while numGuesses <= MAX_GUESSES:
            guess = ''
            #Running a loop until the player enters the correct number:
            while len(guess) != NUM_DIGITS or not guess.isdecimal():
                print(ATTEMPT_TEXT.format(numGuesses))
                guess = input('> ')

            clues = getClues(guess, secretNum)
            print(clues)
            numGuesses += 1

            if guess == secretNum:
                break #The number entered is correct, end the loop.
            if numGuesses > MAX_GUESSES:
                print(TRIES_FAIL)
                print(SECRET_NUM_REVEAL.format(secretNum))

        #Ask the player if they want to play again.
        print(PLAY_AGAIN)
        if not input('> ').lower().startswith(Y):
            break
    print(THANKS)

#If the program is run (instead of imported), run the game:
if __name__ == '__main__':
    main()