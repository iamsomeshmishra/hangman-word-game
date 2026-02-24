import random
import string as string 
from wordlist import words

def get_valid_word(words):
    word =  "plant"#random.choice(words) # randomly chooses any word from the list
    while ('_' in word or ' ' in word):
        word = word.choice(words)
    
    return word



def hangman():
    word = get_valid_word(words)
    word_letters = set(word)  # letters in the word
    alphabet = set(string.ascii_uppercase)
    used_letters = set() # what the user has guessed
    
    lives = 6
    
    # getting user input
    while len(word_letters) > 0 and lives > 0:
        # letters used
        print("You have ", lives,"lives left and you have used these letters: ", ' '.join(used_letters))
        
        
        # what current word is (ie W - O - R - D)
        word_list = [letter if letter in used_letters else '-' for letter in word]
        print("Current word:", ' '.join(word_list))
        
        
        user_letter = input("Guess a letter: \n").upper()
        if (user_letter in alphabet - used_letters):
            used_letters.add(user_letter)
            
            if (user_letter in word_letters):
                word_letters.remove(user_letter)
                
            else:
                lives -= 1 # takes away a life if wrong
                print("Your letter, ", user_letter, " is not in word.")
        
        
        elif (user_letter in used_letters):
            print("You have already used that character. Please try again.")
        else:
            print("Invalid character. Please try again.")
    
    #  gets here when len(word_letters) == 0 OR when lives == 0
    if lives == 0:
        print("You died! The word was ", word,"!!")
    else:
        print("You guessed the word correctly ", word,"!!")



hangman()