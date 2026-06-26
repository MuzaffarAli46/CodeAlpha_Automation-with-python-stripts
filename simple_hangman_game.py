import random 

words = ["apple", "banana" , "grapes", "mango", "watermelon", "gava"]
word = random.choice(words)

guessed = ["_"] * len(word)
attempts = 6 
guessed_letter = []

print ("welcome to the simple hangman game")
print ("guess the letter ")
print (" ".join(guessed))

while attempts > 0 and "_" in guessed:
    letter = input ("\n enter the letter").strip().lower()

    if not letter . isalpha() or len(letter) != 1 :
        print ("please enter only alphabet")
        continue
    
    if letter in guessed_letter:
        print ("\n you already guess that alphabet")
        continue

    guessed_letter.append(letter)

    if letter in word :
        print ("correct")

        for i in range (len(word)):

            if word[i] == letter:
                guessed[i] = letter 

    else:
        attempts -= 1 
        print ("attempts left! ", attempts)
    print ("-".join (guessed))


if "_" not in guessed:
    print ("congratualation you are won")
    print ("the word was ", word)

else :
    print ("better luck try next time")
    print ("the word was ", word)