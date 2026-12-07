from os import write
import random

print("Vítejte ve hře Hangman!")
print("Myslím si slovo a vy se ho snažíte uhodnout.")
if input("Chcete hrát? (ano/ne): ").lower() != "ano":
    print("Dobře, možná příště. Nashledanou!")
    exit()
else:
    print("Skvělé! Začínáme.")
    random_words = ["a","about","all","also","and","as","at"]
    print("máte 5 pokusů na uhodnutí slova.")
    tries = 5
    word = random.choice(random_words)
    guess = input(f"Myslím si slovo na {len(word)} písmen. : ")
    tryes = input(f"Zbývá vám {tries} pokusů. Zadejte písmeno nebo celé slovo: ")
    tryes = input(f"Zbývá vám {tries} pokusů. Zadejte písmeno nebo celé slovo: ")
    tryes = input(f"Zbývá vám {tries} pokusů. Zadejte písmeno nebo celé slovo: ")
    tryes = input(f"Zbývá vám {tries} pokusů. Zadejte písmeno nebo celé slovo: ")

    if tryes in word:
         tries -= 1
        
    if guess.lower() in word:
            print("Správně! Slovo obsahuje toto písmeno.")
    else:
            print("Špatně! Slovo neobsahuje toto písmeno.")
    
    if tries == 0:
        print("Bohužel, vyčerpali jste všechny pokusy. Slovo bylo:", word)

    if guess.lower() == word:
        print("Gratuluji! Uhodl jste celé slovo!")